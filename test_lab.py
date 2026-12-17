import math
import unittest
from lab import lab13


def same(value, expected):
    if isinstance(expected, (float, int)):
        if not math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-10):
            raise AssertionError(f"Observed {value}, expected {expected}")
    else:
        for x, y in zip(value, expected, strict=True):
            same(x, y)


class Chapter13(unittest.TestCase):
    def test_experiment(self):
        r = lab13(None)
        same(r[0]['pentagon'] < .03, True)
        same(r[-1]['pentagon'] > 2.7, True)


if __name__ == "__main__":
    unittest.main()
