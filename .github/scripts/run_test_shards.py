#!/usr/bin/env python3
"""Run one unittest file in several parallel processes without changing any test.

Batch #109. test_search.py held about 26 of the 37 CI minutes because its 361 browser
tests ran one after another. This runner gives each of N worker processes every N-th
test (sorted by test id), so the same tests run with the same assertions, each worker
with its own HTTP server, browser and module state, exactly as when the file runs alone.

    python .github/scripts/run_test_shards.py --shards 4 .github/scripts/test_search.py -- --site _site

Arguments after "--" are passed to the test file as its own command-line arguments.
The parent fails if any worker fails, crashes, or if the workers together did not run
every collected test exactly once. Worker output is printed whole, one worker at a time.
Python 3.9+ and the standard library are sufficient.
"""

import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

RESULT_PREFIX = "ESA_SHARD_RESULT "


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def collect(path, test_args):
    """Import the test file as __main__ would see it and return its sorted test cases."""
    sys.argv = [str(path)] + list(test_args)
    sys.path.insert(0, str(Path(path).resolve().parent))
    spec = importlib.util.spec_from_file_location("esa_sharded_tests", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    tests = list(flatten(unittest.defaultTestLoader.loadTestsFromModule(module)))
    return sorted(tests, key=lambda test: test.id())


def partition(ids, shards):
    """Round-robin split of sorted ids; every id lands in exactly one shard."""
    if shards < 1:
        raise ValueError("shards must be at least 1")
    ordered = sorted(ids)
    return [ordered[index::shards] for index in range(shards)]


def run_worker(path, index, shards, test_args):
    tests = collect(path, test_args)
    mine = set(partition([t.id() for t in tests], shards)[index])
    suite = unittest.TestSuite(t for t in tests if t.id() in mine)
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
    sys.stdout.flush()
    print(RESULT_PREFIX + json.dumps({
        "shard": index, "collected": len(tests), "ids": sorted(mine),
        "ran": result.testsRun, "ok": result.wasSuccessful(),
    }), flush=True)
    return 0 if result.wasSuccessful() else 1


def run_parent(path, shards, test_args):
    started = time.monotonic()
    procs, logs = [], []
    for index in range(shards):
        cmd = [sys.executable, __file__, "--worker", str(index), "--shards", str(shards),
               str(path), "--"] + list(test_args)
        # A temporary file, not a pipe: a full pipe would block a worker until the parent
        # reads it, silently turning the parallel run back into a sequential one.
        log = tempfile.TemporaryFile(mode="w+", encoding="utf-8")
        logs.append(log)
        procs.append(subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT))
    outputs = []
    for proc, log in zip(procs, logs):
        proc.wait()
        log.seek(0)
        outputs.append(log.read())
        log.close()
    failed = False
    summaries = []
    for index, (proc, output) in enumerate(zip(procs, outputs)):
        print("=" * 20 + " shard %d/%d (exit %d) " % (index + 1, shards, proc.returncode) + "=" * 20)
        print(output, end="" if output.endswith("\n") else "\n")
        lines = [line for line in output.splitlines() if line.startswith(RESULT_PREFIX)]
        if proc.returncode != 0 or len(lines) != 1:
            failed = True
            continue
        summaries.append(json.loads(lines[0][len(RESULT_PREFIX):]))
    if not failed:
        collected = {s["collected"] for s in summaries}
        ran = [test_id for s in summaries for test_id in s["ids"]]
        if (len(collected) != 1 or len(ran) != len(set(ran))
                or len(ran) != collected.pop()
                or sum(s["ran"] for s in summaries) != len(ran)):
            print("Shard coverage check failed: tests were lost or duplicated.")
            failed = True
        else:
            print("All %d tests ran exactly once across %d shards in %.1f s."
                  % (len(ran), shards, time.monotonic() - started))
    return 1 if failed else 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    test_args = []
    if "--" in argv:
        cut = argv.index("--")
        argv, test_args = argv[:cut], argv[cut + 1:]
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--shards", type=int, default=4)
    parser.add_argument("--worker", type=int)
    parser.add_argument("test_file", type=Path)
    options = parser.parse_args(argv)
    if not 1 <= options.shards <= 16:
        parser.error("--shards must be between 1 and 16")
    if options.worker is not None:
        if not 0 <= options.worker < options.shards:
            parser.error("--worker must be in [0, shards)")
        return run_worker(options.test_file, options.worker, options.shards, test_args)
    return run_parent(options.test_file, options.shards, test_args)


if __name__ == "__main__":
    sys.exit(main())
