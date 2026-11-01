#!/usr/bin/env python3
"""Regression checks for secret-safe diagnostic output."""

import importlib.util
import pathlib
import sys
import unittest
from unittest import mock


SCRIPT_DIR = pathlib.Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, SCRIPT_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


DAL = load("dal", "dal.py")
REDIS = load("analyze_redis", "analyze-redis.py")
MONGO = load("analyze_mongo", "analyze-mongo.py")
MYSQL = load("analyze_mysql", "analyze-mysql.py")
POSTGRES = load("analyze_postgres", "analyze-postgres.py")
ENABLE_STATS = load("enable_pg_stats", "enable-pg-stats.py")


class DiagnosticPrivacyTest(unittest.TestCase):
    def test_log_messages_are_reduced_to_severity(self):
        self.assertEqual(DAL._log_severity("ERROR password=secret"), "ERROR")

    def test_redis_diagnostics_omit_keys_and_arguments(self):
        slowlog = "1\n1700000000\n250\nGET\ncustomer:42\n127.0.0.1:1234\n"
        self.assertEqual(REDIS.parse_slowlog_get(slowlog)[0]["command"], "GET")
        self.assertNotIn("customer:42", str(REDIS.parse_slowlog_get(slowlog)))
        bigkeys = 'Biggest string found "customer:42" has 100 bytes'
        self.assertNotIn("customer:42", str(REDIS.parse_bigkeys(bigkeys)))

    def test_mongo_profiler_query_omits_command_bodies(self):
        self.assertNotIn("JSON.stringify", MONGO.QUERY_SLOW_QUERIES)

    @mock.patch.object(MONGO, "run_ssh_query")
    def test_mongo_selects_explicit_database(self, run_ssh_query):
        run_ssh_query.return_value = (0, "{}", "")
        MONGO.run_mongosh_query("mongo", "db.stats()", database="customer_data")
        command = run_ssh_query.call_args.args[1]
        self.assertIn("customer_data", command)
        self.assertIn("authSource=admin", command)
        self.assertEqual(
            MONGO.run_mongosh_query("mongo", "db.stats()", database="bad/name")[0],
            2,
        )

    @mock.patch.object(DAL.subprocess, "run")
    def test_cpu_usage_is_reported_as_vcpu_and_percent(self, run):
        run.return_value.returncode = 0
        run.return_value.stdout = (
            '{"data":{"metrics":['
            '{"measurement":"CPU_USAGE","values":[{"value":0.75}]},'
            '{"measurement":"CPU_LIMIT","values":[{"value":1.0}]}'
            ']}}'
        )
        metrics = DAL.get_all_metrics_from_api("env", "service")
        self.assertEqual(metrics["cpu_memory"]["cpu_usage_vcpu"], 0.75)
        self.assertEqual(metrics["cpu_memory"]["cpu_percent"], 75.0)

    def test_postgres_query_fields_remove_literals(self):
        result = POSTGRES.AnalysisResult("db", "PostgreSQL", "now")
        POSTGRES.parse_batched_analysis(
            {
                "blocked_queries": [{"query": "SELECT 'secret@example.com'"}],
                "locks": [{"query": "SELECT 'token-12345'"}],
            },
            result,
        )
        self.assertNotIn("secret@example.com", str(result.blocked_queries))
        self.assertNotIn("token-12345", str(result.locks))
        long_secret = "A" * 300
        self.assertNotIn(
            long_secret[:50],
            POSTGRES.redact_query_text(f"SELECT '{long_secret}'", limit=200),
        )
        for query in (
            "SELECT $$secret@example.com$$",
            "SELECT $tag$customer@example.com$tag$",
            "SELECT E'escaped secret'",
            "SELECT 42 /* customer@example.com */",
            "SELECT '550e8400-e29b-41d4-a716-446655440000'",
        ):
            redacted = POSTGRES.redact_query_text(query)
            self.assertEqual(redacted, "SELECT [query text omitted]")

    def test_credentials_are_redacted_before_truncation(self):
        uri = "postgresql://user:" + ("S" * 300) + "@database.example/app"
        self.assertNotIn("S" * 20, DAL.redact_sensitive_text(uri, limit=100))

    @mock.patch.object(DAL, "run_railway_command")
    def test_ssh_argv_matches_current_cli(self, run):
        run.return_value = (0, "ok\n", "")
        DAL._ctx = DAL.RailwayContext()
        DAL.run_ssh_query("database", "echo ok", max_attempts=1)
        argv = run.call_args.args[0]
        self.assertEqual(argv, ["ssh", "--service", "database", "--", "echo ok"])
        self.assertNotIn("--native", argv)

    @mock.patch.object(DAL, "run_railway_command")
    def test_log_fallback_keeps_explicit_ids(self, run):
        run.return_value = (0, "INFO\n", "")
        DAL._ctx = DAL.RailwayContext("project", "environment", "service-id")
        DAL.get_recent_logs("service-name")
        argv = run.call_args.args[0]
        self.assertIn("project", argv)
        self.assertIn("environment", argv)
        self.assertIn("service-id", argv)
        self.assertNotIn("service-name", argv)

    def test_preload_library_paths_are_preserved_and_quoted(self):
        libraries = ENABLE_STATS.parse_preload_libraries(
            "$libdir/custom-plugin, pg_stat_statements"
        )
        self.assertEqual(libraries, ["$libdir/custom-plugin", "pg_stat_statements"])
        self.assertEqual(ENABLE_STATS.quote_sql_literal("custom'plugin"), "'custom''plugin'")

    @mock.patch.object(DAL.subprocess, "run")
    def test_deployment_status_is_environment_scoped(self, run):
        run.return_value.returncode = 0
        run.return_value.stdout = (
            '{"data":{"deployments":{"edges":[{"node":{"status":"SUCCESS"}}]}}}'
        )
        self.assertEqual(
            DAL.get_deployment_status("db", "service", "production"), "SUCCESS"
        )
        variables = run.call_args.args[0][2]
        self.assertIn('"environmentId": "production"', variables)
        self.assertIn('"serviceId": "service"', variables)

    def test_api_helper_distinguishes_project_tokens(self):
        helper = (SCRIPT_DIR / "railway-api.sh").read_text()
        self.assertIn('TOKEN_HEADER="Project-Access-Token"', helper)

    def test_ha_logs_only_accept_successful_named_members(self):
        members = {"postgres-primary", "postgres-replica"}
        self.assertTrue(
            POSTGRES.is_successful_cluster_member(
                "postgres-primary", "SUCCESS", members
            )
        )
        self.assertFalse(
            POSTGRES.is_successful_cluster_member("unrelated-api", "SUCCESS", members)
        )
        self.assertFalse(
            POSTGRES.is_successful_cluster_member(
                "postgres-primary", "FAILED", members
            )
        )

    def test_mysql_processlist_omits_query_text(self):
        result = MYSQL.MySQLAnalysisResult("db", "mysql", "now")
        MYSQL.parse_mysql_data(
            {
                "global_status": {"Uptime": "1"},
                "processlist": [
                    {"Id": "1", "Command": "Query", "Info": "SELECT 'secret'"}
                ],
            },
            result,
        )
        self.assertNotIn("secret", str(result.active_processes))


if __name__ == "__main__":
    unittest.main()
