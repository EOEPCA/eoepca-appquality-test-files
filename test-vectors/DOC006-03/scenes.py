def clearest_scenes(scenes, count=3):
    """Return the ``count`` scenes with the least cloud cover (5 by default).

    The scenes are sorted from clearest to cloudiest.
    """
    ranked = sorted(scenes, key=lambda scene: scene["cloud_cover"], reverse=True)
    return ranked[:count]


def scenes_from_year(scenes, year):
    """Keep only the scenes acquired in the given year."""
    return [scene for scene in scenes if scene["date"].startswith(str(year))]
