import math
import pygame

# Recursive Fractal Cherry-Blossom Tree (Pygame)
pygame.init()
W, H = 720, 720
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Living Fractal Tree | PixelDev UI")
clock = pygame.time.Clock()


def draw_branch(x, y, length, angle, depth, sway):
    if depth <= 0:
        return
    nx = x + math.cos(angle) * length
    ny = y + math.sin(angle) * length
    color = (120, 190, 120) if depth > 3 else (74, 222, 128)
    pygame.draw.line(screen, color, (x, y), (nx, ny), max(1, depth))
    if depth <= 2:
        pygame.draw.circle(screen, (244, 114, 182), (int(nx), int(ny)), 4)
    spread = math.radians(24)
    draw_branch(nx, ny, length * 0.74, angle - spread + sway, depth - 1, sway)
    draw_branch(nx, ny, length * 0.74, angle + spread + sway, depth - 1, sway)


t = 0.0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((4, 9, 7))
    draw_branch(W // 2, H - 60, 125, -math.pi / 2, 10, math.sin(t) * 0.03)
    t += 0.04
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
