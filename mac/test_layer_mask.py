"""Run with python3 -m unittest discover -s mac."""

import hashlib
from pathlib import Path
import struct
import tempfile
import unittest

import port_pvz_mac as port


def make_pack(shader):
    base = 112
    payload = b"prefix" + shader + b"suffix"
    header = struct.pack("<4s5IQQ", b"GDPC", 4, 4, 7, 0, 2, base, base + len(payload))
    name = port.MASK_SHADER + bytes(-len(port.MASK_SHADER) % 4)
    directory = struct.pack("<II", 1, len(name)) + name
    entry = struct.pack("<QQ16sI", 6, len(shader), hashlib.md5(shader).digest(), 0)
    return header.ljust(base, b"\0") + payload + directory + entry


class MaskTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "test.pck"
        self.shader = (b"float read_gpu_graph_layer_mask() {\n" + port.MASK_FLOAT % b"maskBase"
                       + b"\nfloat read_crowd_layer_mask() {\n" + port.MASK_FLOAT % b"stateBase + 5.0")

    def test_patch_preserves_layout_and_updates_digest(self):
        self.path.write_bytes(make_pack(self.shader))
        self.assertTrue(port.patch_mac_pck(self.path))
        fixed = port.patch_mask_shader(self.shader)
        self.assertNotIn(b"pow(", fixed)
        self.assertEqual(fixed.count(b"bits >> (layerIndex & 15)"), 2)
        self.assertIn(b"maskBase + float(chunk >> 2)", fixed)
        self.assertIn(b"stateBase + 5.0 + float(chunk >> 2)", fixed)
        expected = make_pack(fixed.ljust(len(self.shader)))
        self.assertEqual(self.path.read_bytes(), expected)
        self.assertFalse(port.patch_mac_pck(self.path))
        self.assertEqual(self.path.read_bytes(), expected)

    def test_changed_second_function_skips_both(self):
        original = make_pack(self.shader.replace(b"5.0 + maskTexel", b"6.0 + maskTexel"))
        self.path.write_bytes(original)
        self.assertFalse(port.patch_mac_pck(self.path))
        self.assertEqual(self.path.read_bytes(), original)

    def test_corrupt_digest_fails_before_write(self):
        original = make_pack(self.shader)[:-20] + bytes(20)
        self.path.write_bytes(original)
        with self.assertRaises(ValueError):
            port.patch_mac_pck(self.path)
        self.assertEqual(self.path.read_bytes(), original)
