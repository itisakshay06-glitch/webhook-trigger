
import subprocess
import sys
import unittest


class TestApplication(unittest.TestCase):

    def test_first_py_execution(self):
        result = subprocess.run(
            [sys.executable, "first.py"],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "vvce mysore111")


if __name__ == "__main__":
    unittest.main()
