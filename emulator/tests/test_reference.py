import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import struct

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run

class DisplayTests(unittest.TestCase):
    def test_geometry(self):
        frame = run.reference()
        self.assertEqual(len(frame), 3872)
        def pixel(x, y):
            return bool(frame[y*22 + x//8] & (128 >> (x%8)))
        self.assertTrue(pixel(3, 0))
        self.assertFalse(pixel(0, 0))
        self.assertTrue(pixel(16, 38))
        self.assertFalse(pixel(28, 38))
        self.assertTrue(pixel(160, 162) is False)

    def test_transport(self):
        frame = run.reference()
        stream = run.model_stream(frame)
        self.assertEqual(len(stream), 4224)
        self.assertEqual(run.check_rows(stream), frame)
        with self.assertRaises(ValueError):
            run.check_rows(stream[:-1])
        corrupted = bytearray(stream)
        corrupted[1] = 9
        with self.assertRaises(ValueError):
            run.check_rows(corrupted)

    def test_png(self):
        with TemporaryDirectory() as d:
            output = Path(d)/"test.png"
            run.write_png(output, run.reference(), 2)
            data = output.read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", data[16:24]), (352,352))

if __name__ == "__main__":
    unittest.main()
