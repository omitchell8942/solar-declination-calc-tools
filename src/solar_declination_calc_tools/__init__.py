"""Solar declination calculation tools.

Exposes the public API:

- ``solar_declination(day_of_year)``
- ``declination_degrees(day_of_year)``
- ``declination_radians(day_of_year)``
- ``SolarDeclinationError``
"""

from .core import (
    SolarDeclinationError,
    declination_degrees,
    declination_radians,
    solar_declination,
)

__all__ = [
    "SolarDeclinationError",
    "declination_degrees",
    "declination_radians",
    "solar_declination",
]
