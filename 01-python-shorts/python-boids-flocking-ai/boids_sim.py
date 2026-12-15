import math
import random
import pygame

# Craig Reynolds Boids Swarm AI (Pygame)
pygame.init()
W, H = 720, 720
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Boids Swarm AI | PixelDev UI")
clock = pygame.time.Clock()

boids = [[random.uniform(60, W - 60), random.uniform(60, H - 60),
          random.uniform(-3, 3), random.uniform(-3, 3)] for _ in range(85)]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((3, 8, 12))
    for i, b in enumerate(boids):
        ax = ay = cx = cy = sx = sy = n = 0
        for j, o in enumerate(boids):
            if i == j:
                continue
            dx, dy = o[0] - b[0], o[1] - b[1]
            d = math.hypot(dx, dy)
            if 0 < d < 85:
                ax += o[2]; ay += o[3]
                cx += o[0]; cy += o[1]
                if d < 26:
                    sx -= dx / d; sy -= dy / d
                n += 1
        if n:
            b[2] += ((ax / n) - b[2]) * 0.08 + ((cx / n) - b[0]) * 0.008 + sx * 0.14
            b[3] += ((ay / n) - b[3]) * 0.08 + ((cy / n) - b[1]) * 0.008 + sy * 0.14
        if b[0] < 50: b[2] += 0.4
        if b[0] > W - 50: b[2] -= 0.4
        if b[1] < 50: b[3] += 0.4
        if b[1] > H - 50: b[3] -= 0.4
        sp = max(0.1, math.hypot(b[2], b[3]))
        b[2], b[3] = (b[2] / sp) * 5.0, (b[3] / sp) * 5.0
        b[0] += b[2]; b[1] += b[3]
        pygame.draw.circle(screen, (74, 222, 128), (int(b[0]), int(b[1])), 5)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
