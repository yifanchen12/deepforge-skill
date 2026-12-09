# 本机索引和发布

使用 Python 3.10+ 与 PyYAML。以下 PowerShell 示例从目标项目运行，保持项目查重范围。先确认当前会话实际列出的技能和官方目录。

已有普通本地安装授权且写入范围允许时，直接用下方 install 发布。它使用 ~/.agents/.deepforge 下的短期锁、暂存目录及更新备份。不要手写复制与登记来绕开锁、碰撞检查或失败回滚。若用户明确禁止这些写入，保留已校验的草稿并说明冲突。发现其他目录中的同名技能时，先核实来源和内容，再按授权原位维护或备份迁移。

```powershell
$f = Join-Path $HOME '.agents/skills/deepforge/scripts/forge.py'
python -X utf8 $f list
python -X utf8 $f list 领域关键词
python -X utf8 $f new example-method --out ./drafts --description '替换成具体场景和边界'
# 编辑完整草稿、手工查敏、运行案例后再继续
python -X utf8 $f validate ./drafts/example-method
python -X utf8 $f install ./drafts/example-method --note '填写证据位置及变化'
```

- list 在名称、简介、路径中做不区分大小写的子串检索，仅输出路径。覆盖用户 .agents/skills、默认和自定义 Codex skills、当前目录及祖先 .agents/skills、Codex 插件缓存和 /etc/codex/skills。缓存可能未启用或含旧版本，权限和链接会影响覆盖。结合实际会话清单、额外安装目录与历史索引人工比较近义能力。
- validate 检查 DeepForge 发布约定，比通用格式更严格。检查元数据、章节、入口常规相对链接、调用提示、隐式策略、测试文件和未填模板。它不执行待装代码，不能判断证据质量。凭据模式仅覆盖少数格式，必须人工检查全部内容和变更说明。不要输入或保存密钥。
- install 只写用户 ~/.agents/skills 下的单一包，拒绝已扫描的同名冲突。若旧包位于其他目录或有专用策略，原位保留并按其维护流程更新，另记历史，不复制发布。安装时复核暂存和落盘摘要，忽略 Python 字节码缓存。索引为 CODEX_HOME/deepforge/registry.json，未设置时用 ~/.codex/deepforge/registry.json。每次追加名称、用途、时间、摘要、路径、说明和备份位置。它记录本工具的发布历史，手动修改须另行核实。
- 更新先把旧包完整复制到发现目录外，保留有效内容和用户修改，审阅差异并补回归。用 install PATH --update --note '修订原因、证据与复测位置'。此操作整体替换同名包，旧版移到 ~/.agents/.deepforge/backups 下。回退时将索引中的备份目录作为 PATH 再执行更新。普通发布异常尝试恢复，若断电或锁残留，先确认无进程发布，再对照索引、备份和目标核查恢复。其他目录跨卷或锁定时不要强行覆盖。
- 在新会话核实发现与实际调用。仅有索引记录不足以证明路由。成功后同步维护源副本，防止下次发布覆盖修订。
