# 本地工具 · Local tools

[中文首页](../README.md) · [English](#english)

阅读手册可以直接使用支持技能的助手。以下步骤供需要运行本地工具的人使用。运行前先查看源码。示例从完整仓库根目录开始，单独下载的技能 ZIP 只包含 deepforge 目录及其内容，依赖可直接安装 PyYAML 6.x。

建议使用 Python 3.12 或更高版本，脚本要求至少 3.10。在个人虚拟环境中安装依赖。Windows 若没有 python 命令，可用 py -3 启动已安装的 Python。

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -B -X utf8 deepforge/scripts/forge.py validate deepforge
.\.venv\Scripts\python.exe -B -X utf8 tests/testforge.py
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B -X utf8 deepforge/scripts/forge.py validate deepforge
.venv/bin/python -B -X utf8 tests/testforge.py
```

测试使用隔离的临时目录。正式使用时让助手知道装有 PyYAML 的解释器位置。以下子命令接在上面的 forge.py 后面，替换 validate deepforge。

| 子命令 | 作用 |
| --- | --- |
| `list` | 搜索本机候选路径。可能含未启用的缓存，仍需核对助手清单 |
| `new example-method --out ./drafts --description "适用场景"` | 生成待填写的草稿。先写完并实际验证 |
| `validate ./drafts/example-method` | 静态检查本项目约定和摘要 |
| `install ./drafts/example-method` | 经授权安装新包并登记。更新已有包需另加 `--update`，会整体替换，先核对备份 |
| `install deepforge` | 可选的核心包安装方式。手动安装完成后无需重复安装 |

安装目标为 `~/.agents/skills`。锁、暂存及更新备份位于 `~/.agents/.deepforge`。登记默认写入 `~/.codex/deepforge/registry.json`，设置 CODEX_HOME 后使用该目录下的 deepforge/registry.json。登记只跟踪本工具的操作。手工复制也可以被助手发现。单个包可用 `--update` 从核对过的备份还原。详见[索引手册](../deepforge/references/skill%20registry.md)。

## English

The guides can be read without running code. For local tooling, review the source and use the Windows or macOS/Linux commands above from a full checkout. They create a virtual environment, install PyYAML, validate the package and run isolated tests. Python 3.10+ is required. Prefer 3.12 or newer. The skill-only ZIP omits repository tests and requirements.txt. Install PyYAML 6.x in your environment and tell your assistant which interpreter to use.

Replace `validate deepforge` with `list` to find candidates, or `install deepforge` to install and register the core package once. Skip this if installed manually. Use `new` for a draft, complete it, test it, then validate and install its directory if authorized. See the command table above. Static validation cannot certify safety, research quality or automatic discovery.

The installer targets `~/.agents/skills`. Updates require `--update` and replace the entire package. Review changes first. Locks, staging and backups live under `~/.agents/.deepforge`. To restore, inspect the backup and use its path with the update command. The history is in `$CODEX_HOME/deepforge/registry.json`, defaulting to `~/.codex/deepforge/registry.json`. Manual copies are not tracked. Verify discovery in a new chat.

For download integrity, compare the ZIP with SHA256SUMS.txt on the same release using `Get-FileHash deepforge.zip` or `shasum -a 256 deepforge.zip`. The tool's internal directory digest serves a different purpose and can vary with platform ordering or line endings.
