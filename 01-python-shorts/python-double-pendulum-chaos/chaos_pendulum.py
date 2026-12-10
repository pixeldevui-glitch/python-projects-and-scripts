import math
import pygame

# Double Pendulum Chaos Trail Simulation (Pygame)
pygame.init()
W, H = 720, 720
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Double Pendulum Chaos Art | PixelDev UI")
clock = pygame.time.Clock()

g, m1, m2 = 9.81, 10.0, 10.0
L1, L2 = 135.0, 132.0
a1, a2, v1, v2 = math.pi * 0.78, math.pi * 0.92, 0.0, 0.4
trail = []

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    dt = 1 / 60
    num1 = -g * (2 * m1 + m2) * math.sin(a1)
    num2 = -m2 * g * math.sin(a1 - 2 * a2)
    num3 = -2 * math.sin(a1 - a2) * m2 * (v2**2 * (L2 / 60) + v1**2 * (L1 / 60) * math.cos(a1 - a2))
    den = (L1 / 60) * (2 * m1 + m2 - m2 * math.cos(2 * a1 - 2 * a2))
    v1 += ((num1 + num2 + num3) / den) * dt

    num4 = 2 * math.sin(a1 - a2) * (v1**2 * (L1 / 60) * (m1 + m2) + g * (m1 + m2) * math.cos(a1) + v2**2 * (L2 / 60) * m2 * math.cos(a1 - a2))
    den2 = (L2 / 60) * (2 * m1 + m2 - m2 * math.cos(2 * a1 - 2 * a2))
    v2 += (num4 / den2) * dt

    a1 += v1 * dt
    a2 += v2 * dt

    ox, oy = W // 2, H // 2 - 40
    x1, y1 = ox + L1 * math.sin(a1), oy + L1 * math.cos(a1)
    x2, y2 = x1 + L2 * math.sin(a2), y1 + L2 * math.cos(a2)
    trail.append((int(x2), int(y2)))
    trail = trail[-220:]

    screen.fill((3, 5, 12))
    for i in range(1, len(trail)):
        pygame.draw.line(screen, (244, 114, 182), trail[i - 1], trail[i], 3)
    pygame.draw.line(screen, (56, 189, 248), (ox, oy), (int(x1), int(y1)), 4)
    pygame.draw.line(screen, (244, 114, 182), (int(x1), int(y1)), (int(x2), int(y2)), 4)
    pygame.draw.circle(screen, (253, 224, 71), (int(x2), int(y2)), 12)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
