"""Helper functions for room measurement values."""

CO2_LIMIT_PPM = 1000


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def is_co2_ok(ppm):
    """Return True if the CO2 level is below the limit."""
    if ppm < 0:
        raise ValueError("CO2 value cannot be negative")
    return ppm < CO2_LIMIT_PPM


def average(values):
    """Return the average of a list of readings."""
    if not values:
        raise ValueError("No readings given")
    return sum(values) / len(values)
