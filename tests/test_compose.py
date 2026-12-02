import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image


SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "ui-comparison" / "scripts" / "compose.py"


class ComposeTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.folder = Path(work.name)
        self.before = self.make_capture("before", (480, 320), "#BE2633")
        self.after = self.make_capture("after", (480, 640), "#2363AC")
        self.follow_up = self.make_capture("follow-up", (480, 320), "#32A45C")
        self.output = self.folder / "comparison.png"

    def make_capture(self, name, size, fill):
        path = self.folder / f"{name}.png"
        Image.new("RGB", size, fill).save(path)
        return path

    def run_compose(self, before=None, title="UI comparison"):
        return subprocess.run(
            [
                sys.executable, str(SCRIPT), "--panel-width", "240",
                "--title", title,
                "--before", "Before", str(before or self.before),
                "--after", "After", str(self.after),
                "--after", "Follow-up", str(self.follow_up),
                "--output", str(self.output),
            ],
            capture_output=True,
            text=True,
        )

    def test_order_and_aspect_ratio_with_an_extra_step(self):
        result = self.run_compose()
        self.assertEqual(result.returncode, 0, result.stderr)
        with Image.open(self.output) as output:
            self.assertEqual(output.format, "PNG")
            self.assertEqual(output.size, (872, 570))
            self.assertEqual(output.getpixel((72, 240)), (190, 38, 51))
            self.assertEqual(output.getpixel((350, 240)), (35, 99, 172))
            self.assertEqual(output.getpixel((620, 240)), (50, 164, 92))
            self.assertEqual(output.getpixel((72, 490)), (242, 243, 245))
            self.assertEqual(output.getpixel((350, 490)), (35, 99, 172))

    def test_existing_file_is_preserved(self):
        self.output.write_bytes(b"existing output")
        digest = hashlib.sha256(self.output.read_bytes()).digest()
        result = self.run_compose()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(hashlib.sha256(self.output.read_bytes()).digest(), digest)

    def test_invalid_input_leaves_no_output(self):
        result = self.run_compose(before=self.folder / "missing.png")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_non_ascii_labels_request_a_font(self):
        result = self.run_compose(title="설정 비교")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--font", result.stderr)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
