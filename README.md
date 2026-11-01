<img src="assets/icon.svg" width="64" height="64" alt="">

# div-skills

My personal agent skills for [Claude Code](https://claude.com/claude-code) and [Codex](https://openai.com/codex).

- `claude/` — skills from `~/.claude/skills`
- `codex/` — skills from `~/.codex/skills`

The two sets are mostly identical. Codex also has `code-review` and `workflow`, and `orchestrate` differs slightly (the Claude version sets `disable-model-invocation: true`).

## Install

Copy any skill folder into your own skills directory:

```sh
cp -R claude/<skill> ~/.claude/skills/
cp -R codex/<skill> ~/.codex/skills/
```

Built-in skills shipped by the tools (`.system`, `synced`) are not included.
