"""Core solar declination calculations.

The library uses the Cooper (1969) approximation, which is accurate to about
+/- 1 degree and is the standard engineering formula for solar geometry.

Why Cooper rather than a higher-order ephemeris model?  The brief asks for a
small, dependency-free tool that works for any day of the year.  Cooper's
formula depends only on the day of year, needs no ephemeris tables, and is
deterministic.  The trade-off is that it does not model leap-year drift,
precession, or nutation; those effects are far below the formula's own error.
"""

import math

__all__ = [
    "SolarDeclinationError",
    "declination_degrees",
    "declination_radians",
    "solar_declination",
]


class SolarDeclinationError(ValueError):
    """Raised when the day of year is outside the valid range."""


# Cooper's formula uses the day of year counted from 1 January.
# The 284 offset is the day number of 21 December plus the 10-day phase
# correction that places the solstices and equinoxes correctly.
_OFFSET = 284.0


def _validate_day(day_of_year):
    """Return *day_of_year* as a float after checking it is in range.

    The valid range is 1..366 inclusive because we accept leap years.
    Floats are accepted so callers can interpolate between days, but the
    value must still fall inside the calendar range.
    """
    try:
        day = float(day_of_year)
    except (TypeError, ValueError):
        raise SolarDeclinationError(
            "day_of_year must be a number between 1 and 366"
        ) from None
    if not math.isfinite(day):
        raise SolarDeclinationError(
            "day_of_year must be finite, got {!r}".format(day_of_year)
        )
    if day < 1.0 or day > 366.0:
        raise SolarDeclinationError(
            "day_of_year must be between 1 and 366, got {!r}".format(day_of_year)
        )
    return day


def declination_radians(day_of_year):
    """Return the solar declination in radians for *day_of_year*.

    *day_of_year* is 1-based: 1 January is 1, 31 December is 365 (366 in a
    leap year).  Values outside 1..366 raise :class:`SolarDeclinationError`.
    """
    day = _validate_day(day_of_year)
    return math.radians(23.45) * math.sin(
        math.radians(360.0 / 365.0 * (_OFFSET + day))
    )


def declination_degrees(day_of_year):
    """Return the solar declination in degrees for *day_of_year*.

    This is the same value as :func:`declination_radians` converted back to
    degrees.  It is provided because most engineering tables quote degrees.
    """
    return math.degrees(declination_radians(day_of_year))


def solar_declination(day_of_year):
    """Alias for :func:`declination_degrees`.

    Kept as the short, obvious entry point for callers who do not care about
    units.  The canonical unit-aware names are the two functions above.
    """
    return declination_degrees(day_of_year)
