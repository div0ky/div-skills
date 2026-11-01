<img src="assets/icon.svg" width="64" height="64" alt="">

# div-skills

My personal agent skills for [Claude Code](https://claude.com/claude-code) and [Codex](https://openai.com/codex).

Each folder in `skills/` works in both tools. Claude-only settings live in the `SKILL.md` frontmatter; Codex-only metadata lives in `agents/openai.yaml`.

## Install

Copy any skill folder into your own skills directory:

```sh
cp -R skills/<skill> ~/.claude/skills/
cp -R skills/<skill> ~/.codex/skills/
```

Built-in skills shipped by the tools (`.system`, `synced`) are not included.
