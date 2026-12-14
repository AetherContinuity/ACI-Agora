import io
import pathlib
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import persist_runs  # noqa: E402


def _zip(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, data in entries.items():
            z.writestr(name, data)
    return buf.getvalue()


class PersistRunsTests(unittest.TestCase):
    def test_extract_records_hashes(self):
        with tempfile.TemporaryDirectory() as d:
            files = persist_runs._safe_extract(_zip({"a/b.csv": "x,y\n1,2\n"}), pathlib.Path(d))
            self.assertEqual(files[0]["path"], "a/b.csv")
            self.assertEqual(len(files[0]["sha256"]), 64)
            self.assertTrue((pathlib.Path(d) / "a/b.csv").exists())

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                persist_runs._safe_extract(_zip({"../evil.txt": "x"}), pathlib.Path(d) / "sub")

    def test_run_id_pattern(self):
        text = "ajo 48857832954, artefakti 16374349995, vuosi 2025, runs/48742040083"
        self.assertEqual(persist_runs.RUN_ID.findall(text), ["48857832954", "48742040083"])


if __name__ == "__main__":
    unittest.main()
