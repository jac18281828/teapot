import pathlib
import subprocess
import sys
import tempfile
import unittest

LIT = pathlib.Path(__file__).resolve().parent.parent / "tools" / "lit.py"


class LitTest(unittest.TestCase):
    def exit_status(self, level):
        with tempfile.TemporaryDirectory() as folder:
            image = pathlib.Path(folder) / "image.pnm"
            image.write_bytes(b"P6\n4 2\n255\n" + bytes([level]) * 24)
            return subprocess.run([sys.executable, "-I", LIT, image], capture_output=True).returncode

    def test_a_black_image_fails(self):
        self.assertNotEqual(self.exit_status(0), 0)

    def test_a_lit_image_passes(self):
        self.assertEqual(self.exit_status(90), 0)


if __name__ == "__main__":
    unittest.main()
