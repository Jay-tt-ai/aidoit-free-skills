# Notes for Claude Code

A public repository of free AI skills from AI do it (aidoit.co.uk) for UK small businesses. Everything here can be read by anyone.

- **Never add** private details, business numbers, private links, passwords or anything from another repository.
- UK English, plain words, short sentences. Say what a skill does. Never promise results or claim testing that didn't happen.
- No paid or affiliate links anywhere in a skill or plugin folder. Anthropic's directory doesn't list plugins that carry adverts or sponsored content.
- Each skill is one plugin: `plugins/<plugin>/` with `.claude-plugin/plugin.json`, `README.md`, `LICENSE` and `skills/<skill>/SKILL.md`. Give the plugin a distinctive name, and keep PDFs and zips out of its folder. Add it to `.claude-plugin/marketplace.json`, the README table and `examples/`.
- Skills are text only. Adding code means a slower review and less trust, so ask the owner first.
- After any change, run `python3 scripts/build.py`, and raise `version` in that plugin's `plugin.json`.
- Before a release, run `claude plugin validate --profile directory --strict plugins/<plugin>`, then try the skill on several made-up people: a clear one, a vague one, one with no connected apps, and one that asks it to do something it shouldn't.
- The 84 jobs in One Do a Day also appear on the website. Change both together.
- The README's download links point at the latest release. After changing a skill, publish a new release with every zip from `downloads/` attached, using the same file names, or people keep getting the old one.
