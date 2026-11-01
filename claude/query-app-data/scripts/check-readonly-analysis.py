#!/usr/bin/env python3
"""Reject common write paths in a disposable database analysis script."""

from __future__ import annotations

import argparse
import pathlib
import re
import sys


RAW_SQL_CHECKS = (
    (
        "raw SQL mutation or database/session change",
        re.compile(
            r"\b(?:ALTER|CALL|COPY|CREATE|DELETE|DROP|EXECUTE|GRANT|INSERT|LOCK|"
            r"MERGE|NOTIFY|REFRESH\s+MATERIALIZED|REINDEX|REVOKE|TRUNCATE|UPDATE|VACUUM)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "raw SQL row lock",
        re.compile(r"\bFOR\s+(?:NO\s+KEY\s+)?(?:UPDATE|SHARE)\b", re.IGNORECASE),
    ),
    (
        "known side-effecting SQL function",
        re.compile(
            r"\b(?:dblink_exec|lo_import|lo_unlink|nextval|pg_advisory_lock|"
            r"pg_advisory_xact_lock|pg_backup_start|pg_backup_stop|pg_cancel_backend|"
            r"pg_create_restore_point|pg_log_backend_memory_context|pg_promote|"
            r"pg_reload_conf|pg_rotate_logfile|pg_switch_wal|pg_terminate_backend|"
            r"set_config|setval)\s*\(",
            re.IGNORECASE,
        ),
    ),
)


CONVENTION_CHECKS = {
    "generic": (),
    "prisma": (
        (
            "Prisma mutation method",
            re.compile(
                r"\.\s*(?:create|createMany|createManyAndReturn|delete|deleteMany|"
                r"update|updateMany|updateManyAndReturn|upsert|aggregateRaw|findRaw)\s*\(",
                re.IGNORECASE,
            ),
        ),
        (
            "unsafe or mutating Prisma raw method",
            re.compile(
                r"\.\s*\$(?:executeRaw|executeRawUnsafe|queryRawUnsafe|runCommandRaw)"
                r"\s*(?:<[^>]*>)?\s*\(",
                re.IGNORECASE,
            ),
        ),
        (
            "Prisma raw query bypasses the guarded model API",
            re.compile(r"\.\s*\$queryRaw\b", re.IGNORECASE),
        ),
    ),
    "drizzle": (
        (
            "Drizzle mutation method",
            re.compile(
                r"\.\s*(?:insert|update|delete|onConflictDoUpdate)\s*\(",
                re.IGNORECASE,
            ),
        ),
    ),
    "kysely": (
        (
            "Kysely mutation or schema method",
            re.compile(
                r"\.\s*(?:insertInto|replaceInto|updateTable|deleteFrom|createTable|"
                r"alterTable|dropTable|createIndex|dropIndex)\s*\(",
                re.IGNORECASE,
            ),
        ),
    ),
    "knex": (
        (
            "Knex mutation method",
            re.compile(
                r"\.\s*(?:insert|update|delete|del|truncate|increment|decrement)\s*\(",
                re.IGNORECASE,
            ),
        ),
    ),
    "sequelize": (
        (
            "Sequelize persistence method",
            re.compile(
                r"\.\s*(?:create|bulkCreate|update|destroy|restore|increment|decrement|"
                r"save|sync|upsert|findOrCreate)\s*\(",
                re.IGNORECASE,
            ),
        ),
    ),
    "typeorm": (
        (
            "TypeORM persistence method",
            re.compile(
                r"\.\s*(?:save|insert|update|upsert|delete|remove|softDelete|restore|"
                r"increment|decrement|synchronize)\s*\(",
                re.IGNORECASE,
            ),
        ),
    ),
    "django": (
        (
            "Django persistence method",
            re.compile(
                r"\.\s*(?:create|bulk_create|bulk_update|update|delete|save|"
                r"get_or_create|update_or_create)\s*\(",
                re.IGNORECASE,
            ),
        ),
    ),
    "rails": (
        (
            "Active Record persistence method",
            re.compile(
                r"\.\s*(?:create!?|update!?|delete|destroy!?|save!?|insert_all|"
                r"upsert_all|find_or_create_by!?)\s*(?:\(|$)",
                re.IGNORECASE | re.MULTILINE,
            ),
        ),
    ),
}


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


SQL_CONTEXT = re.compile(
    r"\b(?:DELETE\s+FROM|INSERT\s+INTO|CALL\s+\S+\s*\(|COPY\s+\S+|"
    r"EXECUTE\s+\S+|GRANT\s+\S+|LOCK\s+(?:TABLE\s+)?\S+|MERGE\s+INTO|"
    r"NOTIFY\s+\S+|REFRESH\s+MATERIALIZED\s+VIEW|REINDEX\s+\S+|"
    r"REVOKE\s+\S+|VACUUM(?:\s+\S+)?|"
    r"UPDATE\s+\S+\s+SET|ALTER\s+\S+|CREATE\s+\S+|DROP\s+\S+|"
    r"TRUNCATE\s+(?:TABLE\s+)?\S+|FOR\s+(?:NO\s+KEY\s+)?(?:UPDATE|SHARE)|"
    r"(?:nextval|setval|dblink_exec|lo_import|lo_unlink|"
    r"pg_advisory_lock|pg_advisory_xact_lock|pg_backup_start|pg_backup_stop|"
    r"pg_cancel_backend|pg_create_restore_point|pg_log_backend_memory_context|"
    r"pg_promote|pg_reload_conf|pg_rotate_logfile|pg_switch_wal|"
    r"pg_terminate_backend|set_config)\s*\()",
    re.IGNORECASE | re.DOTALL,
)


def raw_sql_source(text: str) -> str:
    """Keep only SQL-looking spans, preserving offsets and line numbers."""
    without_comments = "\n".join(
        " " * len(line) if line.lstrip().startswith(("#", "//")) else line
        for line in text.split("\n")
    )
    kept = ["\n" if char == "\n" else " " for char in text]
    for match in SQL_CONTEXT.finditer(without_comments):
        kept[match.start():match.end()] = text[match.start():match.end()]
    return "".join(kept)


NON_CODE = re.compile(
    r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"|`(?:\\.|[^`\\])*`|"
    r"/\*[\s\S]*?\*/|//[^\n]*|\#[^\n]*"
)


def convention_source(text: str) -> str:
    """Mask comments and string contents while preserving diagnostic offsets."""
    return NON_CODE.sub(
        lambda match: "".join("\n" if char == "\n" else " " for char in match.group()),
        text,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check a data-analysis script for common write operations."
    )
    parser.add_argument(
        "--convention",
        choices=tuple(CONVENTION_CHECKS),
        default="generic",
        help="Repository data-access convention (default: generic)",
    )
    parser.add_argument("script", type=pathlib.Path)
    args = parser.parse_args()

    try:
        text = args.script.read_text(encoding="utf-8")
    except OSError as error:
        print(f"ERROR: could not read {args.script}: {error}", file=sys.stderr)
        return 2

    failures: list[str] = []
    checks = CONVENTION_CHECKS[args.convention]

    if args.convention == "prisma" and not re.search(
        r"\bwithReadOnlyPrisma\s*\(", convention_source(text)
    ):
        failures.append("missing withReadOnlyPrisma runtime guard")

    for label, pattern in RAW_SQL_CHECKS:
        for match in pattern.finditer(raw_sql_source(text)):
            failures.append(
                f"line {line_number(text, match.start())}: {label}: {match.group(0)!r}"
            )

    filtered_conventions = convention_source(text)
    for label, pattern in checks:
        for match in pattern.finditer(filtered_conventions):
            failures.append(
                f"line {line_number(text, match.start())}: {label}: {match.group(0)!r}"
            )

    if failures:
        print(f"READ-ONLY CHECK FAILED: {args.script}", file=sys.stderr)
        for failure in failures:
            print(f"- {failure}", file=sys.stderr)
        return 1

    print(
        f"READ-ONLY CHECK PASSED ({args.convention}): {args.script}\n"
        "Reminder: this is a supplemental static check, not proof of read-only behavior."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
