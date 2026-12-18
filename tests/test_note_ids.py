"""Regression tests for vault-wide IDs. Run with python -m unittest discover -s tests."""
import concurrent.futures
import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "alvis-memory" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import brain


class NoteIDs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def cli(self, command, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPTS / "brain.py"), command, "--brain", str(self.root), *args],
            capture_output=True, check=True, encoding="utf-8", timeout=45,
        ).stdout

    def test_concurrent_writers(self):
        barrier = threading.Barrier(17, timeout=15)

        def write(number):
            barrier.wait()
            if number == 16:
                return self.cli("profile", "set", "--text", "Teste")
            return self.cli("record", "--title", f"Teste {number}", "--type", "nota",
                            "--folder", f"10-Projetos/p{number % 2}", "--write")

        with concurrent.futures.ThreadPoolExecutor(17) as pool:
            list(pool.map(write, range(17)))
        files = list(self.root.rglob("*.md"))
        self.assertEqual(len(files), 17)
        ids = {brain.read_meta(path)["id"] for path in files}
        self.assertEqual(len(ids), 17)
        self.assertEqual(json.loads(self.cli("audit", "--json"))["total"], 0)

    def test_profile_and_archived_notes(self):
        profile = brain.profile_path(self.root)
        archive = self.root / "90-Arquivo" / "antiga.md"
        for path in (profile, archive):
            path.parent.mkdir()
            path.write_text('---\nid: "20261231-2359"\nstatus: arquivado\n---\n', encoding="utf-8-sig")
        self.assertEqual(brain.new_id(self.root, dt.datetime(2026, 12, 31, 23, 59)), "20270101-0000")
        report = json.loads(self.cli("audit", "--json"))
        self.assertEqual(report["total"], 1)
        issue = report["findings"][0]
        self.assertEqual(issue["issue"], "id_duplicado")
        self.assertCountEqual(issue["paths"], ["memory/perfil.md", "90-Arquivo/antiga.md"])
        self.assertIn("ID duplicado", self.cli("audit"))
        archive.unlink()
        self.assertEqual(brain.new_id(self.root, dt.datetime(2026, 12, 31, 23, 59)), "20270101-0000")

    def test_preview_and_failed_write(self):
        self.cli("record", "--title", "Teste")
        self.assertFalse(list(self.root.iterdir()))
        self.cli("record", "--title", "Teste", "--write")
        with self.assertRaises(subprocess.CalledProcessError):
            self.cli("record", "--title", "Teste", "--write")
        self.cli("record", "--title", "Outra", "--write")
        self.assertEqual(len(brain.id_index(self.root)), 2)
