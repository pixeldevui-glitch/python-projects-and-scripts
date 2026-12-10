import math
import random
import pygame

# 15-Line Core Python Spiral Galaxy Simulation (Pygame)
pygame.init()
W, H = 720, 720
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Spiral Galaxy Simulation | PixelDev UI")
clock = pygame.time.Clock()

ARMS = 6
TWIST = 4.8
TILT = 0.56
STARS = [
    (i % ARMS, (random.random() ** 0.72), (random.random() - 0.5) * 0.42, random.uniform(1.1, 3.0))
    for i in range(420)
]

t = 0.0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((2, 4, 10))
    cx, cy = W // 2, H // 2
    for arm, r_norm, jitter, size in STARS:
        angle = (arm * (2 * math.pi / ARMS)) + r_norm * TWIST + jitter + t * (0.5 + (1 - r_norm) * 0.7)
        rad = (0.04 + r_norm * 0.96) * 280
        x = cx + math.cos(angle) * rad
        y = cy + math.sin(angle) * rad * TILT
        color = (255, 235, 150) if r_norm < 0.28 else ((192, 132, 252) if r_norm < 0.65 else (56, 189, 248))
        pygame.draw.circle(screen, color, (int(x), int(y)), int(size))

    t += 0.02
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
