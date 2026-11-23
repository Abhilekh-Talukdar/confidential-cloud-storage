from pathlib import Path
import subprocess

from django.test import SimpleTestCase


class RuntimeArtifactIgnoreTests(SimpleTestCase):
    def test_local_database_and_uploaded_media_are_gitignored(self):
        repository_root = Path(__file__).resolve().parents[1]
        generated_paths = (
            "db.sqlite3",
            "media/chunks/example/part_1",
            "media/encrypted/example.enc",
        )

        for path in generated_paths:
            with self.subTest(path=path):
                result = subprocess.run(
                    ["git", "check-ignore", "--quiet", "--no-index", path],
                    cwd=repository_root,
                    check=False,
                )
                self.assertEqual(
                    result.returncode,
                    0,
                    f"{path} must remain outside version control",
                )
