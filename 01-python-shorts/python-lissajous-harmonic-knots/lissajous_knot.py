import math
import pygame

# 3D Lissajous Harmonic Knot Simulation (Pygame)
pygame.init()
W, H = 720, 720
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Harmonic Lissajous Knot | PixelDev UI")
clock = pygame.time.Clock()

FX, FY = 5, 7
delta = 0.0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((4, 4, 12))
    cx, cy, rad, steps = W // 2, H // 2, 240, 420
    pts = [
        (cx + math.sin(FX * (i / steps) * 2 * math.pi + delta) * rad,
         cy + math.sin(FY * (i / steps) * 2 * math.pi) * rad)
        for i in range(steps + 1)
    ]
    for i in range(1, len(pts)):
        color = (56, 189, 248) if i % 2 == 0 else (244, 114, 182)
        pygame.draw.line(screen, color, pts[i - 1], pts[i], 3)

    delta += 0.03
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
