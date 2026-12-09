<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<h1 align="center">DeepForge</h1>
<p align="center"><strong>Teach your AI a method by doing real work. Keep what holds up.</strong></p>
<p align="center"><a href="#installation">Install</a> · <a href="#your-first-task">First task</a> · <a href="#field-examples">Examples</a> · <a href="https://github.com/yifanchen12/deepforge-skill/releases/latest/download/deepforge.zip">Download ZIP</a> · <a href="LICENSE">MIT</a></p>

You spend an afternoon with an AI assistant researching a problem, building something and fixing the parts that fail. A week later, you open a new chat for a similar project. How much of that work can you reuse?

**DeepForge helps your assistant turn a successful approach into a skill.** It guides the assistant through finding sources, applying ideas to your task, checking the result and revising it. With your permission, the assistant can package the useful steps, failure cases and checks for another project.

If this saves you a second afternoon, consider [starring the project](https://github.com/yifanchen12/deepforge-skill) or [sharing a problem you ran into](https://github.com/yifanchen12/deepforge-skill/issues).

## New to skills?

A **skill** is a small handbook for an AI assistant. It can include scripts for repeatable tasks. Assistants that support skills can look up the right handbook when you describe a problem in ordinary language.

Suppose your assistant builds a paper screening tool. The buttons look fine in a screenshot, but one is unreachable on a short laptop screen. The assistant fixes the layout and saves a useful check. Try clicking each button and scrolling to the last item. Next time you ask for a bug triage tool, the assistant can apply the same check.

Start with just **DeepForge**. What you save later depends on your projects and what actually works. It runs when you ask your assistant to work. It does not run continuously or retrain the model.

The bundled instructions and templates are primarily in Chinese. Use a multilingual assistant and ask it to work and deliver results in English. Automatic selection was tested mainly with Chinese requests in Codex.

## What can it help with?

| Your problem | What the assistant does | What you can ask for |
| --- | --- | --- |
| You have read the papers but need an experiment | Check primary sources, define a test, run controls and look for counterexamples | Code, tables, traceable references and a draft paper |
| You want to adapt part of a GitHub project | Check the license, trace the code, run it in isolation and try an integration | Architecture notes, a working example and tests |
| Your interface is hard to use | Compare real products, implement changes and check keyboard, narrow screens and recovery | A working page and a record of design decisions |
| You want to learn how a translator handles long sentences | Compare attributed passages, try a translation and test the method on another passage | Examples, conditions and pitfalls |
| You keep explaining the same process | Check for existing skills, save or revise one with permission and try it on a fresh task | A reusable specialist skill with checks |

Results depend on access to sources, files and execution tools. For a quick question or a small edit, just ask normally.

## Installation

**Already using Codex? Start with option 1.** You can also paste the request below if you are unsure whether your assistant supports skills.

### Option 1 · Ask an assistant that supports Agent Skills

Copy this entire block into your assistant.

```text
Please install DeepForge from this repository.
https://github.com/yifanchen12/deepforge-skill
Inspect the contents first. Install only the deepforge folder, including SKILL.md and all subfolders,
in the personal skills directory supported by this assistant.
If a skill with the same name exists, explain the differences before replacing anything.
Tell me where it was installed, whether I need to restart and how to check it in a new chat.
If you cannot install it, walk me through the steps for my device. Report only what you actually did.
```

Reload or restart as directed and open a **new chat**. If the assistant runs in a temporary cloud environment, check whether files survive between chats. Products differ in installation paths and invocation syntax. Codex is the primary tested host.

### Option 2 · Install manually in Codex

1. [Download deepforge.zip](https://github.com/yifanchen12/deepforge-skill/releases/latest/download/deepforge.zip) and extract it. Find the **deepforge** folder with `SKILL.md` directly inside.
2. On Windows, press **Win + R** and enter `%USERPROFILE%`. On macOS, press **⌘ + Shift + G** in Finder and enter `~/`. On Linux, open your home folder. Inside it, open or create `.agents`, then open or create `skills`. You can type the full path to reach hidden folders.
3. Place the entire **deepforge** folder there. If a copy exists, back it up outside the skills directory and compare versions first.
4. Restart Codex and open a new chat. The final path should be `~/.agents/skills/deepforge/SKILL.md`. The tilde means your home folder. Watch out for an extra nested folder.

Reading the guides needs no Python setup. The bundled tools for searching, validating and installing skills require Python 3.10+ and PyYAML. Your assistant can follow the [tool guide](docs/tools.md#english) to set up an isolated environment.

### Option 3 · Try it in a chat without installing

Extract the ZIP. Upload [SKILL.md](deepforge/SKILL.md) and the guide closest to your task, or paste their contents. Choose [research papers](deepforge/references/empirical%20research.md), [interface design](deepforge/references/product%20and%20ui%20audit.md), [source code](deepforge/references/open%20source%20audit.md) or [learning a method](deepforge/references/method%20study.md). Supply [other guides](deepforge/references) if needed.

```text
Use the attached guides for my next task and respond in English.
Ask for any missing material. Separate completed work from things you could not verify.
Leave me a short procedure I can reuse.
```

Attachments apply to the current chat. If the assistant cannot browse, write files or run code, it can still help plan. Source checks, execution, installation and reuse in another chat need the appropriate tools.

## Your first task

**Check the installation** in a new chat.

```text
Read the installed DeepForge skill. Tell me its entry file location and which guide
you would open for interface design. Do not change any files.
```

Look for `deepforge/SKILL.md` and `references/product and ui audit.md`. Check the file reads in the activity log if available. Recognizing a name alone is weak evidence.

**Try a small project** with no materials to prepare.

```text
I need to pick the three most important tasks each morning.
Research a few established approaches. Build a web page I can open locally with eight fictional tasks.
Test the three-item limit, undo, refresh and a narrow phone screen. Fix problems you find.
Give me the page and explain what you borrowed, changed and could not test.
Work in English. Do not install another skill yet.
```

For your own project, describe the goal, available material and desired output. Leave unknowns open. If automatic selection misses, say “Use DeepForge to help me…” or enter `$deepforge` in Codex where supported.

### Keep the method for next time

Once you are happy with the result, try this follow-up.

```text
Turn the methods that worked into a reusable specialist skill.
Check for similar skills first. You may install a new personal skill. Do not overwrite existing ones.
Include the conditions, a failure case and checks. Remove private material.
Tell me its name and location, and suggest a different task to test it.
```

Open another chat. Leave out the previous answer and the skill name. For example, ask for a club application review page with bulk approval, undo and phone support. Check whether the assistant actually opened the new skill and completed the task. Installation, discovery and useful results are three separate checks.

## Field examples

Each row comes from two separate local Codex chats during development. The requests did not name the target skills.

| Initial project | Method saved | Fresh project |
| --- | --- | --- |
| Calibrate a handwritten digit classifier and write a paper | Empirical research audit | Study missing features on Wine data and independently check 259,200 prediction rows |
| Compare data splits for repeated observations | Grouped evaluation | Simulate classification on unseen devices, verify 288,000 predictions and construct a counterexample |
| Research screening products and build an offline paper review tool | Review workbench design | Build a bug triage tool. The two pages passed 68 independent browser checks in total |

The initial tasks authorized installation. Follow-ups asked to reuse local methods. Independent review corrected a figure caption, an interval interpretation and narrow-screen layouts. The final description passed one fixed set of 15 routing checks. Earlier versions missed cases. Selection varies. Mobile checks used simulated viewports and the papers have not been peer reviewed.

This repository distributes the core skill. The generated specialist skills, research data and personal chat logs are excluded. See the [routing examples](deepforge/evals/activation%20cases.md) and [quality checklist](deepforge/evals/quality%20cases.md) to design your own tests.

**The paper screening tool from the first project**

![Paper list and review decisions](docs/screening.png)

<details>
<summary>See the bug triage tool built in a new chat using the same method</summary>

![Priority indicators, filters and ticket details](docs/triage.png)

</details>

These screenshots show project outputs. Names, papers and tickets are fictional. Do not cite the sample papers.

## Common questions

**Do I need an account or API key?** DeepForge is free and has no separate account or key. Your assistant, search tools or compute provider may charge for use. Keep secrets and private data out of chats and saved skills.

**Why can't my next chat find it?** Check the device or remote environment, folder nesting, enabled skills and duplicate copies. Restart and repeat the read-only check.

**Can I use it just once?** Yes. Ask for the result only, with no skill installation or updates. You can also request a draft for review. Be explicit about permission for publishing, spending money or changing existing work.

**How do I update or remove it?** Locate your actual installation and back up edits. For a manual update, move the old folder outside the skills directory and replace it with the new version. To uninstall, move it out and restart. Other generated skills, project files and local registry history remain.

[Tools and development](docs/tools.md#english) · [Security](SECURITY.md) · [MIT license](LICENSE) · [简体中文](README.md)
