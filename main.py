import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

from noise.perlin import Perlin
from render.camera import Camera
from render.renderer import render_world
from world.world_manager import World
from world.ai_director import AIDirector
from player.player import Player
from terrain.ml_biomes import KMeansBiomeAI

WIDTH, HEIGHT = 900, 700

# Environment options
ENVIRONMENTS = {
    "Forest": {"octaves": 5, "height_scale": 25},
    "Desert": {"octaves": 3, "height_scale": 15},
    "Snow": {"octaves": 4, "height_scale": 20},
    "Mountain": {"octaves": 6, "height_scale": 40}
}

# GUI Menu
def gui_menu(screen):
    font = pygame.font.SysFont('Arial', 36)
    small_font = pygame.font.SysFont('Arial', 24)
    clock = pygame.time.Clock()

    buttons = []
    button_width, button_height = 250, 60
    margin = 20
    start_y = HEIGHT//2 - (len(ENVIRONMENTS) * (button_height + margin))//2

    # Create button rectangles and labels
    for i, env_name in enumerate(ENVIRONMENTS.keys()):
        rect = pygame.Rect(WIDTH//2 - button_width//2, start_y + i*(button_height + margin), button_width, button_height)
        buttons.append((rect, env_name))

    running = True
    selected_env = None
    while running:
        screen.fill((30, 30, 40))

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit()
            elif event.type == MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                for rect, name in buttons:
                    if rect.collidepoint(mx, my):
                        selected_env = name
                        running = False

        # Draw buttons
        for rect, name in buttons:
            pygame.draw.rect(screen, (70, 130, 180), rect)
            pygame.draw.rect(screen, (255, 255, 255), rect, 3)
            text_surf = font.render(name, True, (255, 255, 255))
            text_rect = text_surf.get_rect(center=rect.center)
            screen.blit(text_surf, text_rect)

        # Instructions
        instr_surf = small_font.render("Select Environment to Start", True, (200, 200, 200))
        screen.blit(instr_surf, (WIDTH//2 - instr_surf.get_width()//2, start_y - 60))

        pygame.display.flip()
        clock.tick(60)

    return ENVIRONMENTS[selected_env]

# OpenGL Initialization
def init_gl():
    glEnable(GL_DEPTH_TEST)
    glPointSize(2)
    glClearColor(0.08, 0.08, 0.12, 1)
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, WIDTH / HEIGHT, 0.1, 5000)
    glMatrixMode(GL_MODELVIEW)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("ML-AI Terrain Game - Choose Environment")

    # Show GUI menu
    terrain_params = gui_menu(screen)

    # Switch to OpenGL mode
    pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("ML-AI Terrain Game")
    init_gl()

    # Game initialization
    perlin = Perlin(seed=42)
    ai = AIDirector()
    biome_ai = KMeansBiomeAI(k=4)
    world = World(perlin, ai, biome_ai)
    player = Player()
    camera = Camera()
    clock = pygame.time.Clock()
    running = True

    # Apply environment parameters
    ai_params = {
        "octaves": terrain_params["octaves"],
        "height_scale": terrain_params["height_scale"]
    }

    while running:
        clock.tick(60)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                running = False

        player.handle_input()
        world.update(player.x, player.y)
        terrain_height = world.get_height(player.x, player.y)
        player.update(terrain_height)
        ai.observe(player.speed)
        ai.update()
        camera.follow(player)
        render_world(world)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
