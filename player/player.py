import pygame

GRAVITY = -1.2
JUMP_FORCE = 18

class Player:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
        self.z = 50
        self.vz = 0
        self.speed = 4
        self.on_ground = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]: self.y += self.speed
        if keys[pygame.K_s]: self.y -= self.speed
        if keys[pygame.K_a]: self.x -= self.speed
        if keys[pygame.K_d]: self.x += self.speed
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vz = JUMP_FORCE

    def update(self, terrain_height):
        self.vz += GRAVITY
        self.z += self.vz
        if self.z <= terrain_height + 2:
            self.z = terrain_height + 2
            self.vz = 0
            self.on_ground = True
        else:
            self.on_ground = False
