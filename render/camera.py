from OpenGL.GL import *
from OpenGL.GLU import *

class Camera:
    def __init__(self):
        self.distance = 80

    def follow(self, player):
        glLoadIdentity()
        gluLookAt(
            player.x,
            player.y - self.distance,
            player.z + 40,
            player.x,
            player.y,
            player.z,
            0, 0, 1
        )
