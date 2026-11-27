def ndvi(red, nir):
    """Compute the NDVI vegetation index from red and near-infrared reflectance.

    Returns 0.0 when both values are 0, to avoid dividing by zero.
    """
    if red + nir == 0:
        return 0.0
    return (nir - red) / (nir + red)


def cloud_percentage(cloudy_pixels, total_pixels):
    """Percentage of cloudy pixels in a scene."""
    return 100 * cloudy_pixels / total_pixels


def pixel_area_km2(resolution_m):
    """Area of one square pixel in km², given its resolution in metres."""
    return (resolution_m / 1000) ** 2
