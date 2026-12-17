import unittest
from main import anggaran
class T(unittest.TestCase):
    def test_anggaran(self): self.assertEqual(anggaran(500000,[100000,50000],5),(350000,70000))
if __name__=="__main__": unittest.main()
