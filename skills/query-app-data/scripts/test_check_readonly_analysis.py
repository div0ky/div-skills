#!/usr/bin/env python3
"""Regression check for the read-only analysis guard."""

import importlib.util
import pathlib
import tempfile
import unittest


SCRIPT = pathlib.Path(__file__).with_name("check-readonly-analysis.py")
SPEC = importlib.util.spec_from_file_location("readonly_check", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(MODULE)


class ReadOnlyAnalysisCheckTest(unittest.TestCase):
    def test_sql_checks_are_case_insensitive(self):
        cases = {
            "delete from users": True,
            "select * from users for update": True,
            "select nextval('sequence')": True,
            "select count(*) from users": False,
        }
        checks = MODULE.RAW_SQL_CHECKS
        for sql, rejected in cases.items():
            with self.subTest(sql=sql):
                self.assertEqual(any(pattern.search(sql) for _, pattern in checks), rejected)

    def test_prisma_raw_queries_are_rejected(self):
        patterns = MODULE.CONVENTION_CHECKS["prisma"]
        sources = (
            "await prisma.$queryRaw`SELECT pg_terminate_backend(${pid})`",
            "await prisma.items.aggregateRaw({pipeline: [{$out: 'backup'}]})",
        )
        for source in sources:
            self.assertTrue(any(pattern.search(source) for _, pattern in patterns))

    def test_comments_and_display_strings_are_not_sql(self):
        source = '# update the report summary\nprint("delete old display row")\n'
        self.assertFalse(MODULE.SQL_CONTEXT.search(MODULE.raw_sql_source(source)))

    def test_multiline_sql_is_checked(self):
        source = "const sql = `DELETE\nFROM users`;"
        filtered = MODULE.raw_sql_source(source)
        self.assertTrue(
            any(pattern.search(filtered) for _, pattern in MODULE.RAW_SQL_CHECKS)
        )

    def test_all_blocked_sql_families_reach_checks(self):
        sources = (
            "CALL dangerous_proc()",
            "GRANT ALL ON users TO public",
            "SELECT pg_advisory_xact_lock(1)",
            "SELECT pg_terminate_backend(123)",
            "SELECT pg_cancel_backend(123)",
            "VACUUM users",
        )
        for source in sources:
            filtered = MODULE.raw_sql_source(source)
            self.assertTrue(
                any(pattern.search(filtered) for _, pattern in MODULE.RAW_SQL_CHECKS),
                source,
            )

    def test_convention_checks_ignore_comments_and_strings(self):
        source = '// prisma.user.update({ data }) is blocked\nprint("db.delete()")\n'
        filtered = MODULE.convention_source(source)
        self.assertFalse(
            any(
                pattern.search(filtered)
                for _, pattern in MODULE.CONVENTION_CHECKS["prisma"]
            )
        )

    def test_prisma_guard_must_be_called(self):
        source = "// withReadOnlyPrisma\nawait prisma.user.findMany()"
        self.assertIsNone(
            MODULE.re.search(
                r"\bwithReadOnlyPrisma\s*\(", MODULE.convention_source(source)
            )
        )

    def test_drop_extension_reaches_raw_sql_checks(self):
        filtered = MODULE.raw_sql_source(
            "await db.$executeRawUnsafe(`DROP EXTENSION postgis`)"
        )
        self.assertTrue(
            any(pattern.search(filtered) for _, pattern in MODULE.RAW_SQL_CHECKS)
        )


if __name__ == "__main__":
    unittest.main()
