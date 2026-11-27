def kelvin_to_celsius(temperature):
    """Convert a temperature from Kelvin to degrees Celsius.

    Args:
        temperature: Temperature in Kelvin.
        decimals: Number of decimal places to round the result to.

    Returns:
        Temperature in degrees Celsius.
    """
    return temperature - 273.15


def is_daytime(sun_elevation):
    """Return True if the sun is above the horizon."""
    return sun_elevation > 0
