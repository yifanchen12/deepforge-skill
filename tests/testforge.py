"""Run with python -B -X utf8 tests/testforge.py. Every install uses an isolated home."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'deepforge/scripts'))
import forge as f


class Forge(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for mock in (patch.object(Path,'home',return_value=root),
                     patch.object(Path,'cwd',return_value=root),
                     patch.dict(os.environ,CODEX_HOME=str(root/'.codex'))):
            mock.start()
            self.addCleanup(mock.stop)
        self.src = root/'demo'
        self.dest = root/'.agents/skills/demo'
        self.registry = root/'.codex/deepforge/registry.json'
        f.scaffold('demo',root,'查询边界案例，比较错误处理')
        self.doc = self.src/'SKILL.md'
        self.cases = self.src/'evals/cases.md'

    def fill(self):
        for p in (self.doc,self.cases):
            f.write(p,p.read_text(encoding='utf8').replace('[TODO:', '[已填写:'))

    def test_scaffold_blocked(self):
        with self.assertRaises(ValueError):
            f.check(self.src)
        with self.assertRaises(FileExistsError):
            f.scaffold('demo',self.src.parent,'overwrite')

    def test_name(self):
        for name in ('../escape','Demo','a--b','a'*65):
            with self.assertRaises(ValueError):
                f.valid_name(name)

    def test_link(self):
        self.fill()
        f.write(self.doc,self.doc.read_text(encoding='utf8')+'[escape](../)')
        with self.assertRaises(ValueError):
            f.check(self.src)

    def test_policy(self):
        self.fill()
        p=self.src/'agents/openai.yaml'
        f.write(p,p.read_text(encoding='utf8').replace('true','false'))
        with self.assertRaises(ValueError):
            f.check(self.src)

    def test_missing_evaluation(self):
        self.fill()
        f.write(self.cases,'')
        with self.assertRaises(ValueError):
            f.check(self.src)

    def test_sensitive_file(self):
        self.fill()
        f.write(self.src/'.env','')
        with self.assertRaises(ValueError):
            f.check(self.src)

    def test_collision(self):
        self.fill()
        f.write(Path.home()/'.codex/skills/other/SKILL.md',self.doc.read_text(encoding='utf8'))
        with self.assertRaises(ValueError):
            f.install(self.src,False,'')
        self.assertFalse(self.dest.exists())

    def test_metadata_guard(self):
        marker='sk-'+'x'*35
        with self.assertRaises(ValueError):
            f.scaffold('second',self.src.parent,marker)
        self.fill()
        with self.assertRaises(ValueError):
            f.install(self.src,False,marker)
        self.assertFalse(self.registry.exists())

    def test_update_restore(self):
        self.fill()
        f.install(self.src,False,'v1')
        original = f.check(self.dest)
        self.assertTrue(any(name=='demo' for _,name,_ in f.inventory()))
        with self.assertRaises(ValueError):
            f.install(self.src,False,'')
        f.write(self.cases,'new evidence')
        f.install(self.src,True,'v2')
        rows=json.loads(self.registry.read_text(encoding='utf8'))
        self.assertEqual([r['note'] for r in rows],['v1','v2'])
        self.assertNotEqual(f.check(self.dest),original)
        f.install(Path(rows[-1]['backup']),True,'restore')
        self.assertEqual(f.check(self.dest),original)

    def test_rollback_on_registry_failure(self):
        self.fill()
        f.install(self.src,False,'v1')
        original = f.check(self.dest)
        f.write(self.cases,'v2')
        with patch.object(Path,'replace',side_effect=PermissionError),self.assertRaises(PermissionError):
            f.install(self.src,True,'v2')
        self.assertEqual(f.check(self.dest),original)
        self.assertEqual(len(json.loads(self.registry.read_text(encoding='utf8'))),1)


if __name__=='__main__':
    unittest.main(verbosity=2)
