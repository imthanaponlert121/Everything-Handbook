import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "code")]

import handbook  # noqa: E402
import subnet  # noqa: E402


class Pages(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT / "templates", self.root / "templates")
        for folder in handbook.TITLES:
            (self.root / folder).mkdir()
        handbook.write_index(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_new_page_is_valid_after_indexing(self):
        handbook.new(self.root, "guide", "my-guide")
        self.assertTrue(handbook.check(self.root), "index should be out of date")
        handbook.write_index(self.root)
        self.assertEqual([], handbook.check(self.root))

    def test_never_overwrites(self):
        handbook.new(self.root, "note", "one")
        with self.assertRaises(SystemExit):
            handbook.new(self.root, "note", "one")

    def test_reports_broken_link_and_missing_field(self):
        (self.root / "notes" / "bad.md").write_text("---\ntitle: Bad\n---\n[x](gone.md)\n")
        handbook.write_index(self.root)
        errors = "\n".join(handbook.check(self.root))
        self.assertIn("missing field 'updated'", errors)
        self.assertIn("broken link gone.md", errors)


class Subnet(unittest.TestCase):
    def test_slash_26(self):
        result = subnet.describe("192.168.1.70/26")
        self.assertEqual("192.168.1.64", result["network"])
        self.assertEqual("192.168.1.127", result["broadcast"])
        self.assertEqual(62, result["usable_hosts"])

    def test_small_prefixes(self):
        self.assertEqual(2, subnet.describe("10.0.0.0/31")["usable_hosts"])
        self.assertEqual(1, subnet.describe("10.0.0.1/32")["usable_hosts"])


class Backup(unittest.TestCase):
    def run_backup(self, *args):
        return subprocess.run(["bash", str(ROOT / "code" / "backup.sh"), *map(str, args)],
                              capture_output=True, text=True)

    def test_keeps_newest_and_leaves_other_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dest = Path(tmp, "app"), Path(tmp, "backups")
            src.mkdir()
            dest.mkdir()
            (src / "file").write_text("data")
            old = [dest / f"app-2020010{n}-000000.tar.gz" for n in (1, 2, 3)]
            other = dest / "app-data-20200101-000000.tar.gz"
            for path in [*old, other]:
                path.touch()
            result = self.run_backup(src, dest, 2)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual([False, False, True], [p.exists() for p in old])
            self.assertTrue(other.exists())
            self.assertTrue(Path(result.stdout.strip()).stat().st_size > 0)

    def test_refuses_destination_inside_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(2, self.run_backup(tmp, Path(tmp, "inside")).returncode)


if __name__ == "__main__":
    unittest.main()
