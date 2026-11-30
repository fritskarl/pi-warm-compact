import unittest
from pkg import m42_invoices2 as m
P=('load', 'save', 'merge', 'split', 'score', 'filter', 'rank', 'total', 'clean')

class T(unittest.TestCase):
    def test_funcs_run(self):
        for name in dir(m):
            f = getattr(m, name)
            if callable(f) and name.startswith(P):
                self.assertIsInstance(f(list(range(10))), list)

    def test_docstrings(self):
        for name in dir(m):
            f = getattr(m, name)
            if callable(f) and name.startswith(P):
                self.assertTrue(f.__doc__, name + ' has no docstring')

if __name__ == '__main__':
    unittest.main()
