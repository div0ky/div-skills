---
name: query-app-data
description: Investigate an application's database through the repository's existing data-access convention and answer factual or light business-intelligence questions with verified, read-only queries. Use for requests to count, find, segment, aggregate, compare, reconcile, or sanity-check records—for example, "How many contacts have the first name Frank?", "Which locations created the most appointments last month?", or "Do these dashboard totals match the database?" Reuse whatever the repo treats as its canonical database boundary, including Prisma, Drizzle, Kysely, Knex, Sequelize, TypeORM, framework ORMs, or custom database packages. Default to read-only behavior unless the user explicitly requests a database mutation.
---

# Query App Data

Answer the user's question from the configured database by following the repository's real data-access and runtime conventions. Prefer a small disposable analysis script over adding application code.

## Non-negotiable safety

- Treat every request as read-only unless the user explicitly asks to change database data.
- Never infer write permission from a request to investigate, confirm, reconcile, repair, or "check and fix." Ask for explicit write scope if mutation is actually required.
- Never run mutation APIs, arbitrary unsafe SQL, seeds, migrations, schema pushes, admin tasks, or application commands that may write during read-only work.
- Never print connection strings, credentials, tokens, or complete environment files. Identify the database only with a safe environment label or redacted host/database name when useful.
- Minimize exposure of personal or sensitive records. Select only fields needed to answer the question; return aggregates rather than raw rows whenever possible.
- Preserve the user's worktree. Record the starting status, remove only files created for the investigation, and confirm no investigation artifacts remain.

Use layered protection: prefer read-only credentials, add a database-enforced read-only transaction when the repo's stack supports it safely, restrict the script to read APIs, and run the bundled static checker. No single layer replaces inspection of the actual query.

## Workflow

### 1. Discover the repository's data boundary

Stay anchored to the active repository. Do not assume Prisma, JavaScript, a package name, or a connection pattern.

1. Find workspace manifests, dependency files, schemas, migrations, models, and database configuration with `rg --files`.
2. Inspect root and likely database-package manifests, exports, scripts, generated clients, and environment-loading conventions.
3. Search existing imports and call sites to identify the canonical database client, repository layer, ORM model base, or query service. Reuse the public boundary the application uses.
4. Determine whether the repo expects scripts to run from the root, a package directory, a framework console, or an existing task runner.
5. Read enough schema and business code to understand soft deletion, tenancy, lifecycle state, enums, ownership, and business-defined filters.
6. Identify the database engine and the safest available read-only mechanism without exposing credential values.

Useful starting searches:

```bash
rg --files -g 'package.json' -g 'pyproject.toml' -g 'requirements*.txt' -g 'Gemfile' -g '*.csproj' -g 'go.mod' -g 'schema.prisma' -g 'drizzle.config.*' -g 'knexfile.*' -g '.env*'
rg -n 'PrismaClient|drizzle\(|Kysely|knex\(|Sequelize|DataSource\(|ActiveRecord|django\.db|sqlx|DATABASE_URL|DB_HOST' --glob '!node_modules/**'
rg -n 'deletedAt|archivedAt|tenantId|organizationId|workspaceId|discarded_at|is_deleted' --glob '!node_modules/**'
```

Prefer, in order:

1. an existing repository query/reporting harness;
2. the canonical database package or model layer;
3. the repo's configured ORM/query builder directly;
4. the underlying driver only when the higher-level boundary cannot express the analysis.

If multiple data sources are plausible and repository evidence cannot identify the intended one, ask one focused question. Otherwise make the narrowest reasonable interpretation and state it with the result.

### 2. Define the metric before querying

Translate the question into an explicit population, filter, grain, time range, timezone, and aggregation. Infer ordinary semantics from schema and product code rather than grilling the user.

For ambiguous text such as "first name Frank," a reasonable default is an exact, case-insensitive first-name comparison. Do not silently broaden it to substrings, full names, nicknames, or fuzzy matches. State the interpretation in the answer.

Resolve business terms from code when possible. Determine, for example, whether "active contact" excludes soft-deleted, merged, archived, or tenant-inaccessible rows. If two defensible definitions would materially change the answer, compute both cheaply or ask one focused question.

### 3. Create a disposable analysis entrypoint

Use the language and runner already established by the repository: a TypeScript script, Python module, framework console script, Ruby runner file, or equivalent. Do not introduce a different database library merely for analysis.

- Create the script where the repo's module resolution and environment loading work.
- First prefer an existing ignored temp directory. Before creating a new temp path, verify it is ignored with `git check-ignore` or plan to remove it before finishing.
- Use a clear temporary name such as `.codex-tmp/data-analysis-<topic>.<ext>`.
- Import the canonical database boundary rather than reconstructing a connection when practical.
- Keep database access inside one explicit analysis function or transaction.
- Follow the repo's established connection shutdown pattern.
- Do not edit application source merely to expose the query.

Use the repository convention faithfully:

- Prisma: use `count`, `aggregate`, `groupBy`, or narrow `findMany`; wrap the client with the bundled `readonly-prisma.mjs` helper.
- Drizzle: use `select`, aggregate expressions, and a read-only transaction/connection supported by the configured driver; never call `insert`, `update`, or `delete`.
- Kysely: use `selectFrom`; never call `insertInto`, `updateTable`, `deleteFrom`, or schema builders.
- Knex: build `select`, `count`, grouping, or aggregate queries; never call mutation or schema methods.
- Sequelize/TypeORM: use finder/count/aggregate/query-builder read paths with narrow attributes/selects; do not call entity persistence methods.
- Django/Rails or another framework ORM: use its normal read query API through the repo's runner, with the framework environment loaded; avoid callbacks, signals, or helpers that persist records.
- Custom database package: trace its implementation and reuse its read methods. Do not assume a method is read-only from its name alone.

For Prisma, import and use the guard like this, adapting the repo import and provider:

```ts
import { db } from "<repo-db-package>";
import { withReadOnlyPrisma } from "<skill-directory>/scripts/readonly-prisma.mjs";

const result = await withReadOnlyPrisma(
  db,
  { provider: "postgresql" },
  (read) => read.contact.count({
    where: { firstName: { equals: "frank", mode: "insensitive" } },
  }),
);
```

The Prisma helper blocks known mutation methods and unsafe raw APIs. For PostgreSQL/CockroachDB it also issues `SET TRANSACTION READ ONLY` before handing the transaction client to the callback.

For other stacks, prefer an existing read-only database role or connection. Add database-level enforcement only through a mechanism the actual driver guarantees will apply to the same connection and transaction:

- PostgreSQL/CockroachDB: set the current transaction read-only before analysis queries.
- MySQL/MariaDB: use a supported read-only transaction or a dedicated read-only role; do not set session state through a pooled client unless the same acquired connection and cleanup are guaranteed.
- SQLite: use `PRAGMA query_only = ON` on a dedicated analysis connection and close it afterward.
- Other or unknown engines: stay on the framework's read APIs and avoid raw SQL unless a safe read-only mechanism is confirmed.

### 4. Query at the right grain

Choose the smallest database-side query that answers the question:

- Use count APIs for counts.
- Use aggregate APIs or SQL aggregates for sums, averages, minima, maxima, and counts.
- Use group-by APIs for segmentation.
- Fetch actual rows only when needed, with narrow projections, deterministic ordering, and a limit.
- Use application code only for light derived math after the database returns compact aggregates.
- Avoid loading all matching rows to count or sum them in memory.
- Avoid relation fan-out that can double-count entities. Count stable identifiers at the correct grain.

The guarded Prisma adapter blocks every raw-query API because a syntactically read-only `SELECT` can still invoke side-effecting database functions. Stay on Prisma's model read APIs; if they cannot express the question, stop and use a separately approved database-enforced read-only path.

### 5. Check, run, and verify

Run the static checker before every disposable read-only script, selecting the detected convention:

```bash
python3 <skill-directory>/scripts/check-readonly-analysis.py \
  --convention <prisma|drizzle|kysely|knex|sequelize|typeorm|django|rails|generic> \
  <path-to-temp-script>
```

Resolve `<skill-directory>` to the directory containing this `SKILL.md`; use the bundled sibling scripts, not a user-global copy.

Resolve checker findings by rewriting the script; never bypass it for a read-only request. Treat a passing result only as a supplemental check.

Run the script with the repository's package manager, task runner, or framework command from the directory expected by the repo. Do not install dependencies until existing workspace tools and scripts have been checked.

Validate results in proportion to the question:

- Re-run the exact aggregation or a complementary query when a surprising answer matters.
- Reconcile grouped totals to the overall total when categories should be exhaustive.
- Check null, empty-string, soft-delete, tenant, and time-boundary behavior when relevant.
- For ratios, report numerator, denominator, and rounding.
- For time comparisons, use the application's timezone and half-open boundaries (`>= start`, `< end`) unless its conventions say otherwise.
- Distinguish zero matching records from a failed query or wrong database.

### 6. Clean up and answer

Remove the disposable script and any directory created solely for it. Compare final worktree status with the recorded baseline and leave unrelated user changes untouched.

Lead with the answer. Then briefly include:

- the interpretation or business definition used;
- the database environment queried, if safely identifiable;
- important exclusions or caveats;
- the verification performed, especially for surprising or decision-relevant results.

Do not paste the whole temporary script or narrate routine command history unless the user asks. For exploratory BI, present compact tables only when several categories or periods benefit from comparison.

## Explicit write requests

If the user explicitly requests a mutation, restate the exact target records and intended change before execution, follow the repository's normal mutation workflow, and add an appropriate verification query. Do not weaken or bypass the read-only safeguards; use a separate purpose-built script so the authorization boundary is obvious. If the requested scope remains ambiguous or high-impact, pause for confirmation.

## Bundled scripts

- `scripts/check-readonly-analysis.py`: statically reject common mutation methods for the selected data-access convention and dangerous raw SQL before execution.
- `scripts/readonly-prisma.mjs`: optional Prisma adapter that blocks delegate mutation methods and all raw SQL, and sets PostgreSQL/CockroachDB transactions to read-only.
