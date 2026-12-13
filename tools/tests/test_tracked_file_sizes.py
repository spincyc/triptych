from __future__ import annotations

import io
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from scripts import check_tracked_file_sizes as checker


def _init_repo(root: Path) -> None:
    subprocess.run(["git", "-C", str(root), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.com"], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True)


class TrackedFileSizesTests(unittest.TestCase):
    def test_passes_below_thresholds_and_warns_above_warn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            _init_repo(repo)
            (repo / "small.txt").write_bytes(b"a" * 100)
            (repo / "medium.txt").write_bytes(b"b" * 300)
            subprocess.run(["git", "-C", str(repo), "add", "small.txt", "medium.txt"], check=True)

            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = checker.main(["--repo", str(repo), "--warn-bytes", "250", "--fail-bytes", "500"])
            self.assertEqual(code, 0)
            self.assertIn("medium.txt", err.getvalue())
            self.assertIn("1 warning(s)", out.getvalue())

    def test_fails_at_or_above_fail_threshold(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            _init_repo(repo)
            (repo / "huge.json").write_bytes(b"x" * 500)
            subprocess.run(["git", "-C", str(repo), "add", "huge.json"], check=True)

            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = checker.main(["--repo", str(repo), "--warn-bytes", "250", "--fail-bytes", "500"])
            self.assertEqual(code, 1)
            self.assertIn("huge.json", err.getvalue())

    def test_refuses_unmaterialized_tracked_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            _init_repo(repo)
            target = repo / "ghost.json"
            target.write_bytes(b"{}\n")
            subprocess.run(["git", "-C", str(repo), "add", "ghost.json"], check=True)
            target.unlink()

            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = checker.main(["--repo", str(repo), "--warn-bytes", "250", "--fail-bytes", "500"])
            self.assertEqual(code, 2)
            self.assertIn("ghost.json", err.getvalue())


if __name__ == "__main__":
    unittest.main()
