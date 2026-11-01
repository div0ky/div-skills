#!/usr/bin/env python3
"""Regression check for PostgreSQL extension argument validation."""

import importlib.util
import pathlib
import sys
import unittest


SCRIPT = pathlib.Path(__file__).with_name("pg-extensions.py")
sys.path.insert(0, str(SCRIPT.parent))
SPEC = importlib.util.spec_from_file_location("pg_extensions", SCRIPT)
extensions = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
sys.modules[SPEC.name] = extensions
SPEC.loader.exec_module(extensions)


class ExtensionValidationTest(unittest.TestCase):
    def test_only_safe_extension_values_are_accepted(self):
        extensions.validate_extension("pg_stat_statements", "1.10")
        for name, version in [
            ("pg_stat_statements; DROP DATABASE railway", None),
            ("pg_stat_statements", "1.10'; SELECT pg_sleep(10); --"),
        ]:
            with self.subTest(name=name, version=version):
                with self.assertRaises(SystemExit):
                    extensions.validate_extension(name, version)


if __name__ == "__main__":
    unittest.main()
