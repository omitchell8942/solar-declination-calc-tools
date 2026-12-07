# solar-declination-calc-tools

Calculates the solar declination angle for any day of the year using the
Cooper (1969) approximation.

```python
from solar_declination_calc_tools import declination_degrees, declination_radians

# 21 June, day 172 of a non-leap year
declination_degrees(172)   # ~23.44 degrees
declination_radians(172)   # ~0.409 radians
```

## Why this exists

Solar geometry code often needs a declination angle and nothing else.  Pulling
in an ephemeris library for that one number is heavy, and the extra precision
is wasted on the Cooper approximation's own accuracy of about +/- 1 degree.

This package exposes exactly three functions and one exception.  The trade-off
is deliberate: we accept the error of a single closed-form formula in exchange
for zero dependencies and deterministic output for a given day of year.

## The awkward edge

`day_of_year` is 1-based, and 366 is accepted because leap years exist.  If you
pass a date object, convert it to a day number first.  Values outside 1..366
raise `SolarDeclinationError`; so do `NaN`, infinities, and non-numeric inputs.

## API

- `declination_degrees(day_of_year)` -> float, degrees
- `declination_radians(day_of_year)` -> float, radians
- `solar_declination(day_of_year)` -> float, alias for `declination_degrees`
- `SolarDeclinationError` -> `ValueError` subclass raised for invalid input
