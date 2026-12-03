"""Batch #109: the parallel shard runner must run every test exactly once and report failures."""
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_test_shards as rts  # noqa: E402

RUNNER = HERE / "run_test_shards.py"


def demo(body):
    folder = tempfile.mkdtemp()
    path = Path(folder) / "demo_shard_tests.py"
    path.write_text(textwrap.dedent("""
        import argparse, unittest
        p = argparse.ArgumentParser(); p.add_argument("--site", required=True); o = p.parse_args()
        class Demo(unittest.TestCase):
            def test_site(self):
                self.assertEqual(o.site, "SITE")
    """) + textwrap.dedent(body))
    return path


def run(path, shards, *extra):
    cmd = [sys.executable, str(RUNNER), "--shards", str(shards), str(path), "--"] + list(extra)
    return subprocess.run(cmd, capture_output=True, text=True, timeout=120)


class ShardRunnerTests(unittest.TestCase):
    def test_partition_is_exact_cover(self):
        ids = ["t%03d" % i for i in range(361)]
        for shards in (1, 2, 3, 4, 7, 16, 400):
            parts = rts.partition(ids, shards)
            flat = [x for part in parts for x in part]
            self.assertEqual(sorted(flat), sorted(ids))
            self.assertEqual(len(flat), len(set(flat)))
            self.assertLessEqual(max(map(len, parts)) - min(map(len, parts)), 1)
        with self.assertRaises(ValueError):
            rts.partition(ids, 0)

    def test_all_tests_pass_and_arguments_reach_the_file(self):
        body = "".join("class Extra%d(unittest.TestCase):\n    def test_x(self): pass\n" % i for i in range(9))
        out = run(demo(body), 4, "--site", "SITE")
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertIn("All 10 tests ran exactly once across 4 shards", out.stdout)

    def test_more_shards_than_tests(self):
        out = run(demo(""), 3, "--site", "SITE")
        self.assertEqual(out.returncode, 0, out.stdout)
        self.assertIn("All 1 tests ran exactly once across 3 shards", out.stdout)

    def test_failure_in_any_shard_fails_the_run(self):
        body = """
        class Broken(unittest.TestCase):
            def test_fails(self):
                self.assertEqual(1, 2)
        """
        out = run(demo(body), 2, "--site", "SITE")
        self.assertEqual(out.returncode, 1)
        self.assertIn("FAILED", out.stdout)

    def test_import_error_fails_the_run(self):
        out = run(demo(""), 2)  # --site missing: argparse exits in every worker
        self.assertEqual(out.returncode, 1)

    def test_invalid_shard_count_is_rejected(self):
        out = run(demo(""), 0, "--site", "SITE")
        self.assertNotEqual(out.returncode, 0)


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]])
