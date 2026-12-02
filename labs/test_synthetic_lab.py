"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import unittest


def private_file_mode(mode):
    # Review supplied permission bits; no host changes.
    return isinstance(mode,int) and not isinstance(mode,bool) and 0 <= mode <= 0o777 and (mode & 0o077) == 0 and (mode & 0o100) == 0

class Tests(unittest.TestCase):
    def test_private(self):
        self.assertTrue(private_file_mode(0o600))
        self.assertTrue(private_file_mode(0o400))
    def test_exposed_or_executable(self):
        for mode in (0o644,0o640,0o700,0o4777,-1,True):
            self.assertFalse(private_file_mode(mode))

if __name__ == "__main__":
    unittest.main()
