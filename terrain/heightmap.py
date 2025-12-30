def fbm(perlin, x, y, octaves, height_scale):
    value = 0
    amplitude = 1
    frequency = 0.01
    max_amp = 0

    for _ in range(octaves):
        value += perlin.noise(x * frequency, y * frequency) * amplitude
        max_amp += amplitude
        amplitude *= 0.5
        frequency *= 2

    return (value / max_amp) * height_scale
