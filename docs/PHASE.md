# PHASE 相位工作室 · One-prompt build

[中文首页](../README.md) · [English](#english) · [网页源文件](phase/index.html) · [单独下载蒸馏出的技能](https://github.com/yifanchen12/deepforge-skill/releases/download/v1.0.0/offline-motion-poster.zip)

## 唯一一条用户输入

> 用 DeepForge 深入学习 GitHub 上的 vibe-motion/skills 和 Higgsfield Vibe Motion，给我做一个能离线打开的单文件互动动态海报设计网站，让人一打开就看到惊艳的原创视觉和有节奏的动效，能自由改字、调风格、播放和导出，实测打磨后把方法蒸馏成可复用的本地技能。

在一个空目录中启动全新的 Codex CLI 聊天，使用 gpt-6-astra 和本机已安装的技能。没有提供设计稿、源码、配色方案或后续指令。此前一次连接中断，重新开聊后原句重试。这里衡量的是用户输入次数。助手自行查资料、调用工具、写代码、测试和修改了多轮。

## 两种参考分别学到了什么

| 参考 | 学到的做法 | 在 PHASE 中怎么检查 |
| --- | --- | --- |
| [vibe-motion/skills 固定版本](https://github.com/vibe-motion/skills/tree/f558ec411484b7b20893dff0a1d4408dd386044c) | 把主动作拆成阶段，用时间和参数决定每帧。源码审查还发现单个 HTML 模板可能依赖在线脚本 | 断网打开，来回拖时间线，在同一时刻比对预览和导出 |
| [Higgsfield 公开演示](https://www.youtube.com/watch?v=yvuVH6Zg5Vk) | 把修改文字、调整视觉和查看动画放在同一个编辑过程 | 播放中切换构图、改标题、换配色，再保存并重新打开 |

两个参考来源相互独立。[Higgsfield 旧入口](https://higgsfield.ai/vibe-motion)在研究时已重定向。这里借鉴公开展示的交互，未使用其付费服务、模型或品牌素材，也没有打包上游技能库。图形由浏览器本地绘制。

## 一个被实验推翻的判断

最初以为按 30 fps 录制 8 秒就能拿到 240 帧。实际解码几次只得到 146、124 和 164 帧。降低预览负载仍不稳定，于是改为逐帧提交并显式给出时间戳。最终文件解码得到 240 帧、8 秒。这个失败案例和“解码后再验收”的规则进入了新技能。

## 自己试一次

1. 选择流动波场，输入两行标题。拖动主图，再拖时间线，检查文字是否可读。
2. 导出 PNG。浏览器支持所需视频编码能力时也可导出 WebM。页面演示用的 MP4 是外部录制的界面预览。
3. 保存可编辑 HTML 或项目数据后重开。重要设计请主动导出，浏览器草稿可能因路径、设置或清理而丢失。
4. [可选技能包](https://github.com/yifanchen12/deepforge-skill/releases/download/v1.0.0/offline-motion-poster.zip)含手册、模板、脚本和失败检查。它与 DeepForge 分开安装。解压后将整个 offline-motion-poster 文件夹交给助手按个人技能方式安装，已有同名版本先比较。

独立 Chrome 复核 70/70 项通过，覆盖断网编辑、播放、导出、回读和不同视口。320 像素宽度下顶部演示按钮文字可能折行。手机为浏览器模拟。视频能力因浏览器和设备而异。README 动图和视频由 Chrome 按时间采样，切换了页面自带选项并输入标题，随后压缩编码。网页本身保持交付原件。

## 第二个聊天的复用测试

> 给独立书展「纸上潮汐 / TIDES IN PRINT」做一张可以离线编辑、播放、导出静帧的双语动态海报。用纸张、油墨和翻页的节奏，换成长标题也要看得清。交付单文件 index.html，实际在浏览器验证。仅写当前目录，不访问其他项目或聊天记录，不改已安装技能，不外发、不付费、不启动其他模型。

这是另一次独立请求，不计入第一件作品的生成过程。新聊天在约 15.7 秒时成功读取已安装的 offline-motion-poster 入口。它完成了[《纸上潮汐》](https://yifanchen12.github.io/deepforge-skill/print/)。外层另用离线 Chrome 暂停播放、更换长标题和油墨颜色，导出并解码 1200 × 1600 PNG。技能包中保留创建当时的记录，本次跨聊天验证发生在安装之后。

## English

The [original prompt](#唯一一条用户输入) asked DeepForge to study both references, create a striking offline motion poster editor, test it and distill a local skill. The successful fresh Codex CLI chat used gpt-6-astra, existing local skills, one user message and multiple autonomous tool and revision cycles. A disconnected attempt was restarted with the same wording. No design assets or follow-up instructions were supplied.

The pinned GitHub project informed timing and repeatable rendering. Public Higgsfield materials informed live editing. This independent implementation draws graphics locally. It does not use the vendor's model or bundle upstream code.

Real-time capture missed frames. Sequential encoding with explicit timestamps produced 240 decoded frames over eight seconds. The resulting skill includes the template, a generator and export checks. Install the optional ZIP separately. Browser support for WebM varies. Try PNG and editable HTML as well. Save important projects explicitly. Mobile checks used emulation. At 320 px the presentation label may wrap.

Independent offline Chrome checks passed 70/70. The preview samples the real editor in Chrome while changing presets and text. The MP4 is a recording of the interface. The downloadable HTML is byte-identical to the final chat output.

**HTML SHA-256** `7e5cbc9aa43cf6c585f09e7e88e868226d62f8ce7373fdb16d852ba8bac7c1b7`

A second, independent chat requested a bilingual animated book fair poster without naming either skill or supplying the earlier design. Its first skill read loaded offline-motion-poster. [Try Tides in Print](https://yifanchen12.github.io/deepforge-skill/print/). We independently paused playback, changed the title and ink offline, and decoded a 1200 × 1600 PNG. This later transfer test postdates the notes inside the skill archive.
