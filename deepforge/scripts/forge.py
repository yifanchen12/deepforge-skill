"""DeepForge local skill tooling. Python 3.10+, PyYAML. Never executes candidate code."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
from contextlib import contextmanager
from urllib.parse import unquote
import uuid
import yaml


def require(ok, message):
    if not ok:
        raise ValueError(message)


def valid_name(name):
    require(isinstance(name, str) and len(name) <= 64 and
            re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name), 'invalid skill name')


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding='utf-8')


def dump(obj):
    return yaml.safe_dump(obj, allow_unicode=True, sort_keys=False)


def safe(data):
    require(not re.search(rb'-----BEGIN [A-Z ]*PRIVATE KEY-----|sk-[a-zA-Z0-9_-]{30,}|gh[pousr]_[a-zA-Z0-9]{30,}',data),
            'possible credential, inspect privately and rotate if exposed')


def scaffold(name, out, description):
    valid_name(name)
    safe(description.encode())
    dest = out / name
    dest.mkdir(parents=True)
    header = dump(dict(name=name, description=description))
    sections = ['适用场景与触发边界', '操作流程', '决策规则与证据', '质量标准与验证', '注意事项与失败恢复']
    write(dest/'SKILL.md', f'---\n{header}---\n# {name}\n' +
          ''.join(f'\n## {s}\n[TODO: 填写{s}]\n' for s in sections) +
          '\n## 持续复验\n每次使用先核对适用条件。发现反例或新证据时，按 DeepForge 流程修订边界、补充[复用测试](evals/cases.md)，记录变更理由并回归。\n')
    ui = dict(display_name=name, short_description=description[:60],
              default_prompt=f'使用 ${name} 完成任务并验证结果。')
    write(dest/'agents/openai.yaml', dump(dict(interface=ui, policy=dict(allow_implicit_invocation=True))))
    write(dest/'evals/cases.md', '# 独立验证\n[TODO: 正反触发、留出输入、预期、实际、证据与修订]\n')
    print(dest)


def header(path):
    doc = path.read_text(encoding='utf-8-sig')
    m = re.match(r'---\n(.*?)\n---(?:\n|$)', doc, re.S)
    require(m, 'missing frontmatter')
    meta = yaml.safe_load(m[1])
    require(isinstance(meta, dict), 'invalid frontmatter')
    return meta, doc[m.end():]


def inventory():
    home = Path.home()
    ch = Path(os.environ.get('CODEX_HOME') or home/'.codex')
    cwd = Path.cwd()
    roots = [home/'.agents/skills', ch/'skills', home/'.codex/skills',
             ch/'plugins/cache', Path('/etc/codex/skills')]
    roots.extend(p/'.agents/skills' for p in (cwd, *cwd.parents))
    seen = set()
    for root in dict.fromkeys(roots):
        for file in root.rglob('SKILL.md'):
            if file.resolve() in seen:
                continue
            seen.add(file.resolve())
            try:
                meta, _ = header(file)
                yield file.parent, str(meta.get('name', file.parent.name)), str(meta.get('description',''))
            except (OSError, ValueError, yaml.YAMLError):
                yield file.parent, file.parent.name, ''


def ignored(folder, names):
    return [n for n in names if n == '__pycache__' or n.endswith('.pyc')]


def check(path):
    require(not path.is_symlink() and not getattr(path,'is_junction',lambda:False)(), 'linked root')
    sha = hashlib.sha256()
    tested = False
    for file in sorted(path.rglob('*')):
        require(not file.is_symlink() and not getattr(file,'is_junction',lambda:False)(), 'linked member')
        rel = file.relative_to(path)
        if file.is_dir() or '__pycache__' in rel.parts or file.suffix == '.pyc':
            continue
        require(file.is_file() and not file.name.lower().startswith('.env') and
                file.suffix.lower() not in {'.pem','.key','.pfx','.p12'} and '.git' not in rel.parts,
                'unsafe package member')
        data = file.read_bytes()
        safe(data)
        sha.update(rel.as_posix().encode()+b'\0'+hashlib.sha256(data).digest())
        if file.suffix.lower() in {'.md','.yaml','.yml','.json'}:
            doc = data.decode('utf-8-sig')
            require('[TODO:' not in doc, 'unfinished scaffold')
            tested |= rel.parts[0]=='evals' and bool(doc.strip())
            if file.name=='SKILL.md':
                require(file.parent==path, 'nested skill')
                for link in re.findall(r'\]\(([^)\n]+)\)',doc):
                    if re.match(r'https?://|#|mailto:',link):
                        continue
                    target = (path/unquote(link.split('#')[0].strip('<>'))).resolve()
                    require(target.is_relative_to(path.resolve()) and target.exists(), 'missing or escaping local link in SKILL.md')
    meta, body = header(path/'SKILL.md')
    name = meta.get('name')
    valid_name(name)
    require(name==path.name, 'directory/name mismatch')
    desc = meta.get('description')
    require(isinstance(desc,str) and desc.strip() and len(desc)<=1024 and not re.search('[<>]',desc),'invalid description')
    require(not set(meta)-{'name','description','license','allowed-tools','metadata'}, 'unsupported metadata')
    parts = re.split(r'^##+ .+?$',body,flags=re.M)[1:]
    require(len(parts)>=2 and all(p.strip() for p in parts),'need substantive sections')
    ui = yaml.safe_load((path/'agents/openai.yaml').read_text(encoding='utf-8-sig'))
    interface = ui['interface']
    require(all(isinstance(interface.get(k),str) and interface[k].strip()
                for k in ('display_name','short_description','default_prompt')), 'missing UI fields')
    require(re.search(r'\$'+name+r'(?![a-z0-9-])',interface['default_prompt']), 'missing skill invocation')
    require(ui.get('policy',{}).get('allow_implicit_invocation',True) is True,'implicit routing disabled')
    require(tested,'missing evals')
    return dict(name=name,description=desc,sha256=sha.hexdigest())


@contextmanager
def staging(depot):
    # Windows Python creates TemporaryDirectory with an owner-only ACL.
    # A renamed release retains that ACL. Inherit the user skills tree instead.
    folder = depot / ('stage-' + uuid.uuid4().hex)
    folder.mkdir()
    try:
        yield folder
    finally:
        shutil.rmtree(folder)


def install(src, update, note):
    safe(note.encode())
    info = check(src)
    home = Path.home()
    state = Path(os.environ.get('CODEX_HOME') or home/'.codex')/'deepforge'
    registry = state/'registry.json'
    dest = home/'.agents/skills'/info['name']
    depot = home/'.agents/.deepforge'
    require(not depot.resolve().is_relative_to(src.resolve()), 'source contains staging directory')
    state.mkdir(parents=True,exist_ok=True)
    depot.mkdir(parents=True,exist_ok=True)
    dest.parent.mkdir(parents=True,exist_ok=True)
    lock = depot/'install.lock'
    lock.mkdir()
    try:
        records = json.loads(registry.read_text(encoding='utf-8')) if registry.exists() else []
        require(isinstance(records,list),'invalid registry')
        require(not dest.is_symlink() and not getattr(dest,'is_junction',lambda:False)(), 'linked destination')
        for other,name,_ in inventory():
            require(name.casefold()!=dest.name.casefold() or other.resolve()==dest.resolve(),
                    f'name collision at {other}')
        require(dest.exists()==update, 'existing destination requires --update, new destination forbids it')
        if update:
            require((dest/'SKILL.md').is_file() and header(dest/'SKILL.md')[0].get('name')==dest.name,
                    'destination is not the intended skill')
        backup = depot/'backups'/uuid.uuid4().hex/dest.name if update else None
        if backup:
            backup.parent.mkdir(parents=True)
        info.update(time=datetime.now(timezone.utc).isoformat(),path=str(dest),
                    backup=str(backup) if backup else None,note=note)
        records.append(info)
        with staging(depot) as work:
            staged = Path(work)/dest.name
            shutil.copytree(src,staged,ignore=ignored,symlinks=True)
            require(check(staged)['sha256']==info['sha256'],'copy changed')
            pending = state/('registry-'+uuid.uuid4().hex+'.tmp')
            write(pending,json.dumps(records,ensure_ascii=False,indent=2)+'\n')
            if backup:
                dest.rename(backup)
            placed = False
            try:
                staged.rename(dest)
                placed = True
                require(check(dest)['sha256']==info['sha256'],'installed hash mismatch')
                pending.replace(registry)
            except BaseException:
                if placed:
                    dest.rename(staged)
                if backup:
                    backup.rename(dest)
                raise
        print(dest,info['sha256'],registry)
    finally:
        lock.rmdir()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest='action',required=True)
    new = commands.add_parser('new')
    new.add_argument('name')
    new.add_argument('--out',type=Path,required=True)
    new.add_argument('--description',required=True)
    commands.add_parser('list').add_argument('query',nargs='?',default='')
    commands.add_parser('validate').add_argument('path',type=Path)
    publish = commands.add_parser('install')
    publish.add_argument('path',type=Path)
    publish.add_argument('--update',action='store_true')
    publish.add_argument('--note',default='')
    args = cli.parse_args()
    if args.action=='new':
        scaffold(args.name,args.out,args.description)
    elif args.action=='list':
        for path,name,desc in inventory():
            if args.query.casefold() in (name+' '+desc+' '+str(path)).casefold():
                print(path)
    elif args.action=='validate':
        print('OK',check(args.path.absolute())['sha256'])
    else:
        install(args.path.absolute(),args.update,args.note)


if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError,KeyError,TypeError,AttributeError,yaml.YAMLError) as exc:
        raise SystemExit(str(exc) if type(exc)==ValueError else type(exc).__name__+' (check paths, YAML and permissions)')
