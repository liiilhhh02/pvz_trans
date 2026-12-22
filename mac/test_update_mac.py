from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import update_mac as update


class UpdateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.data = self.home / update.DATA
        self.dest = self.home / "升级前备份"

    def test_preserves_data_and_excludes_cache(self):
        for name in ("Csharp/save.res", "Csharp/config.res", "Csharp/Progress/slot",
                     "Mods/test.json", "ModsCache/ignored"):
            path = self.data / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(name)
        update.backup(self.home, self.dest)
        for name in ("Csharp/save.res", "Csharp/config.res", "Csharp/Progress/slot", "Mods/test.json"):
            self.assertEqual((self.dest / name).read_bytes(), (self.data / name).read_bytes())
        self.assertFalse((self.dest / "ModsCache").exists())
        with self.assertRaises(FileExistsError):
            update.backup(self.home, self.dest)

    def test_no_data(self):
        self.assertIsNone(update.backup(self.home, self.dest))
        self.assertFalse(self.dest.exists())

    def test_partial_copy_is_not_presented_as_backup(self):
        (self.data / "Csharp").mkdir(parents=True)
        with patch.object(update.shutil, "copytree", side_effect=OSError("no space")), self.assertRaises(OSError):
            update.backup(self.home, self.dest)
        self.assertFalse(self.dest.exists())

    def test_failed_build_does_not_touch_save(self):
        archive = self.home / "test.zip"
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("test", "test")
        with patch.object(update, "backup") as backup, patch.object(
            subprocess, "run", side_effect=subprocess.CalledProcessError(1, "build")
        ), self.assertRaises(subprocess.CalledProcessError):
            update.build(archive, self.home / "builds", self.home / "cache", self.home)
        backup.assert_not_called()
