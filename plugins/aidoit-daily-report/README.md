# AI do it Daily Report

A short morning report for a small business. The first time, it asks a few questions, one at a time: what your business does, what you're working towards, what you check first thing and where each of those lives. Then it writes a report you can read in about a minute.

## Try saying

- "Set up my daily report."
- "Run my daily report."
- "Take the news out of my daily report and add overdue invoices."

## What it reads and does

It reads only the sources you choose: apps you have already connected to your assistant, things you type in, and the web if you ask for news. It keeps your settings in one file, `daily-report.md`, where your assistant can save files, or gives them to you to keep. To remove them, delete that file.

It contains no code and has no connectors of its own. It sends nothing to AI do it. It prepares messages and suggestions but is told not to send, post, pay, book or delete anything as part of the report.

## If something isn't right

- **It has forgotten your settings:** paste them in, or run the set-up again.
- **A number is missing:** look under "Couldn't check" in the report. The app may need reconnecting.
- **It's too long:** tell it what you skip.

Help and security reports: hello@aidoit.co.uk. Made by [AI do it](https://www.aidoit.co.uk). MIT licence.

## Install in Claude Code

```
/plugin install aidoit-daily-report --marketplace Jay-tt-ai/aidoit-free-skills
```

In the Claude app, go to **Customize > Plugins > Add > Add marketplace** and type `Jay-tt-ai/aidoit-free-skills`.
