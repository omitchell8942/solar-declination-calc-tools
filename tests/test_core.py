import math
import unittest

from solar_declination_calc_tools import (
    SolarDeclinationError,
    declination_degrees,
    declination_radians,
    solar_declination,
)


class TestSolarDeclination(unittest.TestCase):
    def test_equinox_is_near_zero(self):
        # 20 March (day 79) is close to the March equinox; Cooper's formula
        # gives a small positive value, not exactly zero.
        value = declination_degrees(79)
        self.assertLess(abs(value), 1.0)

    def test_june_solstice_is_near_positive_tilt(self):
        # 21 June is day 172 in a non-leap year.
        value = declination_degrees(172)
        self.assertGreater(value, 23.0)
        self.assertLess(value, 23.5)

    def test_december_solstice_is_near_negative_tilt(self):
        # 21 December is day 355 in a non-leap year.
        value = declination_degrees(355)
        self.assertGreater(value, -23.5)
        self.assertLess(value, -23.0)

    def test_radians_matches_degrees(self):
        for day in (1, 79, 172, 266, 355, 366):
            with self.subTest(day=day):
                self.assertAlmostEqual(
                    math.degrees(declination_radians(day)),
                    declination_degrees(day),
                    places=12,
                )

    def test_solar_declination_is_alias_for_degrees(self):
        for day in (1, 100, 200, 300, 366):
            with self.subTest(day=day):
                self.assertEqual(solar_declination(day), declination_degrees(day))

    def test_accepts_float_day(self):
        # Interpolating between days must work; the value should sit between
        # the two integer-day endpoints.
        low = declination_degrees(100)
        high = declination_degrees(101)
        mid = declination_degrees(100.5)
        self.assertLessEqual(min(low, high), mid)
        self.assertGreaterEqual(max(low, high), mid)

    def test_rejects_day_below_one(self):
        with self.assertRaises(SolarDeclinationError):
            declination_degrees(0)

    def test_rejects_day_above_366(self):
        with self.assertRaises(SolarDeclinationError):
            declination_degrees(367)

    def test_rejects_non_finite(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(bad=bad):
                with self.assertRaises(SolarDeclinationError):
                    declination_radians(bad)

    def test_rejects_non_numeric(self):
        for bad in (None, "spring", object()):
            with self.subTest(bad=bad):
                with self.assertRaises(SolarDeclinationError):
                    solar_declination(bad)

    def test_boundaries_are_accepted(self):
        self.assertTrue(math.isfinite(declination_degrees(1)))
        self.assertTrue(math.isfinite(declination_degrees(366)))

    def test_leap_year_day_is_valid(self):
        # 29 February is day 60 in a leap year; it must not be rejected.
        value = declination_degrees(60)
        self.assertGreater(value, -23.5)
        self.assertLess(value, 23.5)


if __name__ == "__main__":
    unittest.main()
