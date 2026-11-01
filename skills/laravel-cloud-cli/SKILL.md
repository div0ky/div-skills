---
name: laravel-cloud-cli
description: "The Laravel Cloud CLI (`cloud`) is installed and authenticated on this machine — use it directly instead of asking the user or saying you lack access. Use when you need to check what's deployed, list/inspect deployments, environments, env vars, databases, run a command on Cloud, tinker, deploy, or debug Ragnarok/Encore/Evergreen/Papertrail on Laravel Cloud."
---

# Laravel Cloud CLI is available here

`cloud` (the Laravel Cloud CLI) is installed at `~/.composer/vendor/bin/cloud`, already on `PATH`,
and **already authenticated** to the **Midtown** org via a saved token in `~/.config/cloud/config.json`.
No `cloud auth` needed. You can call it from Bash yourself — don't tell the user you can't reach Laravel Cloud.

For command conventions (flags per operation, deploy workflow) see the Boost-managed
`deploying-laravel-cloud` skill in `apps/ragnarok/.claude/skills/`. The short version: always pass `-n`;
add `--json` on reads; run `cloud <command> -h -n` to discover options instead of guessing.

## Verified commands

```bash
cloud --version
cloud app:list --json -n
cloud deployment:list <environment-id> --json -n --fields=id,status,commitHash,startedAt
cloud auth:token --list -n
```

## Apps in the Midtown org (production environments)

| App | Root dir | Push-to-deploy |
|---|---|---|
| ragnarok | `apps/ragnarok` | off |
| encore | `apps/encore` | off |
| evergreen | `apps/evergreen` | off |
| papertrail | (separate repo) | on |

Get environment IDs from `cloud app:list --json -n`; don't hard-code them.

## Gotchas

- **This is production.** Read freely (`:list`, `:get`, `deployment:list`). Anything that mutates —
  `deploy`, `ship`, `:create`/`:update`/`:delete`, env var changes, `command:run`, `tinker`,
  `database:open` — needs explicit user approval first.
- **Push-to-deploy is off for ragnarok/encore/evergreen**, so `main` is often ahead of what's live.
  Compare `git rev-parse HEAD` with the latest `commitHash` from `deployment:list` before debugging
  "missing" behavior in prod.
- Env var values come back masked (`*****`). `--show-sensitive` reveals them — only use it when the
  user asks, and never echo secrets back into chat.
- Never use `-q`/`--silent`; they swallow all output, including errors.
- If a command returns 401/unauthenticated, the saved token was revoked — ask the user to run
  `cloud auth` (opens a browser); don't try to create tokens yourself.
