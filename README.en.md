<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<h1 align="center">DeepForge</h1>
<p align="center"><strong>Research in depth. Reproduce the method. Automatically distill what works into a new skill.</strong></p>
<p align="center"><a href="#installation">Install</a> · <a href="#your-first-task">First task</a> · <a href="#four-websites-from-one-sentence-each">Website gallery</a> · <a href="#field-examples">Examples</a> · <a href="https://github.com/yifanchen12/deepforge-skill/releases/latest/download/deepforge.zip">Download ZIP</a> · <a href="LICENSE">MIT</a></p>

**DeepForge is a skill that helps your AI build more skills.** Tell it what you want to learn, whose work to study or what you want to reproduce. It guides the assistant through primary sources, breaks down how a method works, tries it on your project and checks the result against the original. It then **automatically distills what holds up into a specialist skill** and, with permission, installs it for future chats.

New to skills? Think of a skill as a handbook your assistant can find and follow. It can include examples, checks and small programs the assistant can run.

## One prompt with DeepForge → PHASE, an interactive motion poster studio

[**Try it live**](https://yifanchen12.github.io/deepforge-skill/) · [Download the offline HTML](https://github.com/yifanchen12/deepforge-skill/releases/download/v1.0.0/PHASE.html) · [Watch in HD](https://github.com/yifanchen12/deepforge-skill/releases/download/v1.0.0/PHASE.mp4) · [Get the updated poster skill](https://github.com/yifanchen12/deepforge-skill/releases/latest/download/offline-motion-poster.zip) · [How it was made](docs/PHASE.md#english)

[![PHASE in Chrome. Changing the title, composition and palette during playback.](docs/phase.gif)](https://yifanchen12.github.io/deepforge-skill/)

The entire brief, translated from the [original Chinese](docs/PHASE.md), was one sentence.

> Use DeepForge to study GitHub’s vibe-motion/skills and Higgsfield Vibe Motion in depth, build a striking offline single-file interactive motion poster website with original rhythmic visuals, editable text, styling, playback and export, test and refine it, then distill the method into a reusable local skill.

**One prompt, two outputs.** Try changing the title, dragging the composition and exporting a frame. Codex delivered the editor and a reusable `offline-motion-poster` skill. The published HTML is the original output from a chat with that single request. See the linked notes for details.

### What happened in the next chat?

[**Try Tides in Print**](https://yifanchen12.github.io/deepforge-skill/print/) · [Reuse test](docs/PHASE.md#english)

A fresh chat reused the new skill to make a bilingual book fair poster. The request supplied neither the skill name nor the previous design. You can change the title and ink color, then export a 1200 × 1600 PNG offline.

<details>
<summary>See the second design</summary>

[![Tides in Print](docs/print.png)](https://yifanchen12.github.io/deepforge-skill/print/)

</details>

## What changes compared with a regular AI chat?

Suppose you make one request.

> Study some good paper screening tools and build a Chinese-language review desk that fits my workflow.

In a regular chat, you might get sensible advice and a working first version. You can then ask which products informed the design, why particular choices work and whether anyone tested the page. **DeepForge makes those follow-up questions part of the work the assistant takes on from the start.**

| Stage | Where a regular chat might stop | What DeepForge asks the assistant to do next |
| --- | --- | --- |
| Research in depth | List products and common features | Trace claims to official documentation and real workflows. Compare sources and record disagreements and gaps. |
| Learn the method | Notice lists, detail panes and shortcuts | Investigate how reviewers move between items, undo mistakes and retain keyboard focus. Explain when each choice helps. |
| Reproduce it | Suggest a layout or build a first version | Recreate the key interactions in your project. Walk through the same task, compare behavior and adapt the design. |
| Find and fix failures | Show a working screen | Click the decision buttons on a short laptop screen, scroll to the last item and simulate a failed save. Fix problems and repeat the checks. |
| Distill a skill automatically | Leave the result and discussion in the project | Extract transferable decisions, limits, failure cases and checks. Write or improve a specialist skill. |
| Try it elsewhere | Explain the method again next time | With permission, install and register the skill. Use a fresh task to check discovery, application and results. |

A regular chat can do these steps too. The table compares workflows. Judge depth by the sources examined, the behavior reproduced and the tests the result survives. Respect permissions and licenses when studying other people's work.

## One project can produce two deliverables

**The first is the work you asked for.** In this example, you get a usable screening page with sources, test results and known limitations.

**The second is a specialist skill learned from doing the work.** Our screening project produced `evidence-workbench-ui`. One lesson came from a real failure. The page looked fine in a screenshot, yet a decision button was unreachable on a shorter screen. After the fix, the skill gained a concrete check. Click the buttons, scroll to the end and confirm the final item is usable.

That is **automatic skill distillation**. As the assistant works, it tracks what succeeded, what failed and why. It removes project-specific details, writes `SKILL.md` and adds references, test cases or scripts where useful. You do not have to turn a chat transcript into instructions yourself. A fresh chat later used that review method to build a bug triage tool. [See the field examples](#field-examples).

DeepForge checks for existing skills before creating another one. When evidence is thin, it keeps testing or leaves a draft. Installing or updating personal skills requires permission. Testing across chats requires access to a fresh chat. Learning persists in files. No model training runs in the background.

The bundled guides and templates are primarily in Chinese. Ask a multilingual assistant to work in English. Automatic selection was tested mainly with Chinese requests in Codex.

If you want each substantial project to leave you with a tested method, consider [starring DeepForge](https://github.com/yifanchen12/deepforge-skill) or [sharing what happened on your project](https://github.com/yifanchen12/deepforge-skill/issues).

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

**Try the full process in one message.** You need no materials. This example authorizes a new personal skill. For a trial without installation, replace the last line with “Leave a skill draft only.”

```text
I need to pick the three most important tasks each morning.
Study several established prioritization methods in depth. Choose one that fits,
then reproduce it in a local web page with eight fictional tasks.
Explain what you learned, why you chose it and when it makes poor choices. Work in English.
You may save and install a new personal skill from the tested method. Do not overwrite existing work.
```

Look for a working page, a record of the choices and tests, and an automatically generated skill if the evidence is strong enough. Check whether the assistant tried cases where urgency and importance pull in opposite directions. Ask for the skill name, scope, installation path and outstanding checks.

For your own project, describe what to study, what to build and what material is available. If automatic selection misses, say “Use DeepForge to help me…” or enter `$deepforge` in Codex where supported.

### How do I know the method transferred?

Open a fresh chat. Leave out the previous answer and the skill name. Try a different set of tasks.

```text
I am organizing a club event. I need to confirm the venue, design a poster,
reply to a sponsor, sort photos and check the budget. I can work on only two today.
Find out what information you still need, rank the tasks and explain what would change the ranking.
```

Check whether the assistant opened the new skill and adapted the method to a different setting and number of tasks. Installation, discovery and useful results are separate checks.

## Field examples

### Four websites from one sentence each

Each prototype started with a single sentence in a fresh Codex chat. All four chats picked up DeepForge on their own, with no follow-up instructions or manual edits. The prompts below are translated from Chinese. The recording shows the sites running in a browser.

![Board selection, architectural layers, planetary orbits and character transitions](docs/web/four-sites.gif)

#### OFFPISTE · Snowboarding

> Build a bold, motion-rich website for a snowboard brand that helps me choose the right board.

Choose a board by terrain, experience, weight and boot size, then separate its layers to see the wood core.

![A rider on a steep slope beside lime lettering and the board finder](docs/web/offpiste.jpg)

#### INTERVAL · Architecture

> Create an animated portfolio for a contemporary architecture practice that lets visitors immerse themselves in different spaces.

Explore four projects through a photographic index. Drag a slider to separate the roof, walls and floor of a shared schematic model.

![A courtyard reflected in water above an architectural project index](docs/web/interval.jpg)

#### ORBIT · Astronomy

> Build a beautiful interactive science website where I can explore the solar system and see the planets move.

Select a planet, zoom in and change the simulation speed to compare orbits. Sizes and distances are simplified for visibility.

![Interactive planetary orbits with Earth selected and time controls below](docs/web/orbit.jpg)

#### Shanhai Weiyang · Fantasy game

> Build a motion-rich promotional site for an East Asian fantasy adventure game where players can explore its characters and world.

Explore locations by moving across a panoramic landscape, then switch between three illustrated characters.

![A fantasy landscape of floating peaks, pavilions and waterfalls](docs/web/shanhai.jpg)

These are desktop previews of prototypes. On some narrow mobile screens, the last planet card is partly clipped and the game’s location button can be blocked.

### Web design · Wild Scoop

> Build a website for a mountain-inspired ice cream shop where visitors can choose a flavor.

[Try a different scoop](https://yifanchen12.github.io/deepforge-skill/scoop/). Each selection changes the landscape, ingredient illustration and tasting notes. Save your favorites locally.

[![Wild Scoop showing wild blueberry](docs/scoop.jpg)](https://yifanchen12.github.io/deepforge-skill/scoop/)

### Web design · RIFT

> Build an underground electronic festival site that makes people want to attend and lets them plan their own schedule.

[Explore the lineup](https://yifanchen12.github.io/deepforge-skill/rift/). Pick sets, check for clashes and export your schedule to a calendar.

[![RIFT poster and interactive timetable](docs/rift.jpg)](https://yifanchen12.github.io/deepforge-skill/rift/)

### Web design · AUREL independent watchmaking

> Build a product site for an independent luxury watchmaker where visitors can explore the movement.

[Explore the movement](https://yifanchen12.github.io/deepforge-skill/atelier/). Select a numbered part, zoom in and see how it fits into the mechanism. The watch is a concept image with a simplified mechanical illustration.

[![AUREL interactive movement viewer](docs/atelier.jpg)](https://yifanchen12.github.io/deepforge-skill/atelier/)

### Same product, different brand

> Build an ice cream lab website where visitors can combine two scoops of their choice.

[Mix a cup at Twirl Lab](https://yifanchen12.github.io/deepforge-skill/twirl/). Wild Scoop invites visitors to browse one flavor at a time. Twirl Lab puts the sundae in the center with a separate selector for each scoop. The animation shows real selections in the browser.

[![Twirl Lab flavor pairing demo](docs/twirl.gif)](https://yifanchen12.github.io/deepforge-skill/twirl/)

All four fictional brands started with one-sentence briefs. The previews show working sites, some revised after review.

### Research writing · From handwritten digits to wine classification

The first project studied how reliable a classifier’s confidence scores were. The assistant wrote up the experiment and saved its audit method as a skill. In a fresh chat it applied that method to missing features and independently recomputed 259,200 prediction rows.

![Digits draft, page 6, alongside the Wine draft, page 3](docs/calibration.png)

### Experiment design · Will the model work on a new device?

Random row splits can overstate performance when the same subject appears repeatedly. The study on the left developed a grouped evaluation method. The simulated device audit on the right reused it, checked 288,000 predictions and constructed a counterexample.

![Repeated observations study, page 3, and simulated device audit, page 1](docs/groups.png)

Click to enlarge these excerpts from Chinese research drafts. They have not been peer reviewed. The specialist skills were installed with permission. The default package contains DeepForge alone.

## Common questions

**Do I need an account or API key?** DeepForge is free and has no separate account or key. Your assistant, search tools or compute provider may charge for use. Keep secrets and private data out of chats and saved skills.

**Why can't my next chat find it?** Check the device or remote environment, folder nesting, enabled skills and duplicate copies. Restart and repeat the read-only check.

**Can I use it just once?** Yes. Ask for the result only, with no skill installation or updates. You can also request a draft for review. Be explicit about permission for publishing, spending money or changing existing work.

**How do I update or remove it?** Locate your actual installation and back up edits. For a manual update, move the old folder outside the skills directory and replace it with the new version. To uninstall, move it out and restart. Other generated skills, project files and local registry history remain.

[Tools and development](docs/tools.md#english) · [Security](SECURITY.md) · [MIT license](LICENSE) · [简体中文](README.md)
