import unittest

import statlib


class TestZDist(unittest.TestCase):
    def test_zscore_mean_zero(self):
        """Ensure the zscore is equal to 0 when x matches the mean."""
        self.assertEqual(statlib.zscore(x=0, mean=0, stdev=1), 0.0)
        self.assertEqual(statlib.zscore(x=15, mean=15, stdev=5), 0.0)
        self.assertEqual(statlib.zscore(x=-35, mean=-35, stdev=3.14), 0.0)

    def test_zscore_stdev_zero(self):
        """Ensure the zscore raises ZeroDivisionError with a stdev of 0."""
        with self.assertRaises(ZeroDivisionError):
            statlib.zscore(x=0, mean=0, stdev=0)


if __name__ == "__main__":
    unittest.main()
