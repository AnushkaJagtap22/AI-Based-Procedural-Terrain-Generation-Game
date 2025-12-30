from terrain.chunk import Chunk, CHUNK_SIZE

class World:
    def __init__(self, perlin, ai, biome_ai, view_distance=3):
        self.perlin = perlin
        self.ai = ai
        self.biome_ai = biome_ai
        self.view_distance = view_distance
        self.chunks = {}

    def update(self, x, y):
        cx = int(x // CHUNK_SIZE)
        cy = int(y // CHUNK_SIZE)
        params = self.ai.terrain_params()
        for dx in range(-self.view_distance, self.view_distance + 1):
            for dy in range(-self.view_distance, self.view_distance + 1):
                key = (cx + dx, cy + dy)
                if key not in self.chunks:
                    self.chunks[key] = Chunk(key[0], key[1], self.perlin, params, self.biome_ai)

    def get_height(self, x, y):
        cx = int(x // CHUNK_SIZE)
        cy = int(y // CHUNK_SIZE)
        chunk = self.chunks.get((cx, cy))
        if not chunk: return 0
        lx = int(x % CHUNK_SIZE)
        ly = int(y % CHUNK_SIZE)
        return chunk.vertices[lx * CHUNK_SIZE + ly][2]
