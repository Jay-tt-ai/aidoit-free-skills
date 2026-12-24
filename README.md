# Free AI skills for small businesses

![Free AI skills for small businesses, by AI do it](images/free-ai-skills.png)

**Free, ready-made skills for Claude, ChatGPT, Gemini and Grok.** A skill is a set of plain-English instructions that teaches your AI assistant to do one job properly, such as writing a daily business report. Add it once, then ask for the job in a few words. You don't need to write code.

Made by [AI do it](https://www.aidoit.co.uk), plain-English AI guides for UK small businesses. On a phone, the [Free AI skills page](https://www.aidoit.co.uk/free-skills) is easier: you can copy a skill with one button.

## The skills

| Skill | What it does | Start by saying | Download |
|---|---|---|---|
| **Daily report** | Asks a few questions about your business, then writes a one-minute morning report: what needs you, what's on today and how your numbers moved. | "Set up my daily report." | [daily-report.zip](https://github.com/Jay-tt-ai/aidoit-free-skills/raw/main/downloads/daily-report.zip) |
| **One Do a Day** | A 12-week diary. You pick one big goal, and it helps you do one small job a day towards it. | "Help me set a One Do a Day goal." | [one-do-a-day.zip](https://github.com/Jay-tt-ai/aidoit-free-skills/raw/main/downloads/one-do-a-day.zip) |

See what you'd get: [an example daily report](examples/daily-report.md) and [a filled-in diary week](examples/one-do-a-day.md). Both are made up.

## Add a skill

Use a download link in the table above, and don't unzip the file.

### Claude, free or paid

1. Go to **Customize > Skills**.
2. Press **+**, then **Create skill**, then **Upload a skill**, and choose the zip.
3. Start a new chat and say the line from the table.

"Code execution and file creation" has to be on in **Settings > Capabilities**. [Claude's own instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Claude, paid: get every skill, and new ones as they're added

1. Go to **Customize > Plugins**.
2. Press **Add**, then **Add marketplace**, then **Add from a repository**.
3. Type `Jay-tt-ai/aidoit-free-skills` and add the skills you want.

[Claude's own instructions](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

### Gemini

In a web browser, open [gemini.google.com](https://gemini.google.com), go to **Skills**, press **Create**, then **Upload**, and choose the zip. You need to be 18 or over. [Google's own instructions](https://support.google.com/gemini/answer/17094296)

### ChatGPT

On a Business, Enterprise, Healthcare or Edu plan, go to **Plugins**, open the **Skills** tab, press **Add**, then **Upload from your computer**. [OpenAI's own instructions](https://help.openai.com/en/articles/20001066) On any other plan, use the copy and paste version.

### Any other assistant: copy and paste

Open the [daily report](paste/daily-report.txt) or [One Do a Day](paste/one-do-a-day.txt) version, copy all of it and paste it into a new chat.

*Steps checked on 23 and 24 December 2026. Menus change often, so follow the company's own page if yours looks different.*

## Good to know

- **Nothing comes to us.** The skills are plain text instructions. They have no code that runs and send nothing to AI do it. Your assistant's own privacy rules still apply.
- **You stay in charge.** The skills prepare things. They're told not to send, post, pay or book anything without your yes.
- **Leave out** passwords, bank details and customers' private details.
- **AI gets things wrong.** Check facts, figures and messages before you rely on them.
- **Read before you add.** That goes for any skill from anyone. Ours are here: [daily report](plugins/aidoit-daily-report/skills/daily-report/SKILL.md) and [One Do a Day](plugins/one-do-a-day/skills/one-do-a-day/SKILL.md).

## Prefer paper, or a web page?

Print [the free One Do a Day week](printable/one-do-a-day-free-week.pdf), or use the [free online diary](https://www.aidoit.co.uk/tools/one-do-a-day).

## What should we make next?

[Tell us the job you'd like to hand over](../../issues/new?template=ask-for-a-skill.yml), or email hello@aidoit.co.uk. To hear about new skills, [join the Monday email](https://www.aidoit.co.uk/newsletter).

## Questions people ask

### What is an AI skill?

A folder with a text file, `SKILL.md`, that tells an AI assistant how to do a job: what to ask you, what to check and how to set out the answer. The assistant reads it when the job comes up. A prompt is for one go. A skill is for a job you do again and again.

### Are these skills free?

Yes. You can use, change and share them. Your AI assistant may have its own paid plans, but Claude lets you add skills on its free plan too.

### Can I use Claude skills in ChatGPT or Gemini?

These ones, yes. They're plain text and don't use anything only Claude has. If your plan won't take an upload, use the copy and paste version.

### How do I get a daily business report from AI?

Add the Daily report skill and say "Set up my daily report". It asks what your business does, what you want to know each morning and where that lives, then writes the first one. On plans that allow scheduled tasks, your assistant can run it each morning.

### Do I need to connect my email or calendar?

No. You can type things in. If you've already connected apps to your assistant, the daily report can read the ones you choose.

## Using and changing them

The skills are free to use, change and share under the [MIT licence](LICENSE). The AI do it and One Do a Day names, logos, artwork and printable aren't part of it, so please give your own version its own name. [What the licence covers](NOTICE.md)

AI do it is independent. These skills aren't made or endorsed by Anthropic, OpenAI or Google.
