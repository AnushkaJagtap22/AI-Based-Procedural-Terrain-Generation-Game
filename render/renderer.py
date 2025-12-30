from OpenGL.GL import *
from terrain.biomes import biome_color

def render_world(world):
    glBegin(GL_POINTS)
    for chunk in world.chunks.values():
        for i, (x, y, h) in enumerate(chunk.vertices):
            biome = chunk.biomes[i]
            glColor3f(*biome_color(biome))
            glVertex3f(x, y, h)
    glEnd()
