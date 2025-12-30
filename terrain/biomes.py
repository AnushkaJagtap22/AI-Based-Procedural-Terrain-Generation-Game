BIOME_COLORS = {
    0: (0.0, 0.2, 0.6),   # Water
    1: (0.1, 0.7, 0.2),   # Plains
    2: (0.5, 0.4, 0.2),   # Hills
    3: (1.0, 1.0, 1.0)    # Mountains
}

def biome_color(biome_id):
    return BIOME_COLORS.get(biome_id, (1, 0, 1))
