import unittest

def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

class TestLeapYear(unittest.TestCase):
    def test_divisible_by_4(self):
        self.assertTrue(is_leap(2024))

    def test_century(self):
        self.assertFalse(is_leap(1900))

    def test_divisible_by_400(self):
        self.assertTrue(is_leap(2000))

    def test_normal_year(self):
        self.assertFalse(is_leap(2026))

unittest.main(argv=["tests"], exit=False, verbosity=2)
