import unittest
from fractions import Fraction

from my_sum import sum


class TestSum(unittest.TestCase):

    def test_list_int(self):
        """
        Test that it can sum a list of integers.
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_list_fraction(self):
        """
        Test that it can sum a list of fractions.
        """
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)


if __name__ == "__main__":
    unittest.main()


"""
TEST RESULTS:

The unit tests executed and produced two different results.
The first test passed because the sum of 1, 2, and 3
correctly equals 6.

The second test failed because the expected answer was
1, but the actual result was 9/10.

This does not mean the sum function is broken.
It shows that the test detected a difference between
the expected result and the actual result.

Unit testing helps identify mistakes and verify that
individual parts of a program produce the correct results.
"""