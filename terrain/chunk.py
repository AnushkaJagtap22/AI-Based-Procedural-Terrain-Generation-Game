from terrain.heightmap import fbm
import numpy as np

CHUNK_SIZE = 32

class Chunk:
    def __init__(self, cx, cy, perlin, params, biome_ai):
        self.vertices = []
        self.biomes = []

        heights = np.zeros((CHUNK_SIZE, CHUNK_SIZE))
        for x in range(CHUNK_SIZE):
            for y in range(CHUNK_SIZE):
                wx = cx * CHUNK_SIZE + x
                wy = cy * CHUNK_SIZE + y
                h = fbm(perlin, wx, wy, params["octaves"], params["height_scale"])
                heights[x][y] = h

        features = []
        positions = []
        for x in range(CHUNK_SIZE):
            for y in range(CHUNK_SIZE):
                h = heights[x][y]
                sx = heights[min(x+1,31)][y] - h
                sy = heights[x][min(y+1,31)] - h
                slope = abs(sx) + abs(sy)
                features.append([h, slope])
                positions.append((cx*32+x, cy*32+y, h))

        features = np.array(features)

        if biome_ai.centroids is None:
            biome_ai.fit(features)

        biome_ids = biome_ai.predict(features)

        for i in range(len(positions)):
            self.vertices.append(positions[i])
            self.biomes.append(biome_ids[i])
