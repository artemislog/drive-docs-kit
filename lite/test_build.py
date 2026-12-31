import unittest
from build import build

class TestIndex(unittest.TestCase):
    def setUp(self):
        self.row = dict(title="</script><b>",summary="S",tags=["T"],category="C",
                        url="https://docs.google.com/document/d/EXAMPLE/edit")
    def test_escape(self):
        self.assertNotIn(self.row["title"], build([self.row]))
    def test_reject(self):
        for url in ("javascript:void(0)", "https://docs.google.com.invalid/x", ""):
            with self.assertRaises(ValueError):
                build([dict(self.row,url=url)])
    def test_extra(self):
        with self.assertRaises(ValueError):
            build([dict(self.row,private="hidden")])
