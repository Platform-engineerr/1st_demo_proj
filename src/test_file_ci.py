import unittest
import importlib.util
from pathlib import Path


MODULE_PATH = Path(__file__).with_name("file-ci.py")
SPEC = importlib.util.spec_from_file_location("file_ci", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Could not load file-ci.py")
file_ci = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(file_ci)


class FileCiTest(unittest.TestCase):
    def test_get_message(self):
        self.assertEqual(file_ci.get_message(), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
