import math

try:
    import pygame
except ImportError:
    pygame = None


def simulate_black_hole_headless(steps: int = 120):
    cx, cy = 310.0, 288.0
    x, y = cx + 140.0, cy
    vx, vy = 0.0, math.sqrt(18000 / 140.0)
    dt = 0.033
    print("Headless Black Hole Orbit Sample (install pygame for 60fps window):")
    for step in range(steps):
        dx, dy = cx - x, cy - y
        r_sq = dx * dx + dy * dy + 220.0
        dist = math.sqrt(r_sq)
        force = 18000.0 / r_sq
        vx += (dx / dist) * force * dt
        vy += (dy / dist) * force * dt
        x += vx * dt * 2.2
        y += vy * dt * 2.2
        if step % 20 == 0:
            print(f"  frame={step:3d}  r={dist:6.1f}  pos=({x:6.1f}, {y:6.1f})")


if __name__ == "__main__":
    if pygame is None:
        simulate_black_hole_headless()
    else:
        pygame.init()
        screen = pygame.display.set_mode((620, 580))
        clock = pygame.time.Clock()
        cx, cy = 310.0, 290.0
        stars = []
        for i in range(120):
            ang = (i / 120) * math.tau
            r = 85 + (i * 37) % 190
            vm = math.sqrt(18000 / r)
            stars.append([cx + math.cos(ang) * r, cy + math.sin(ang) * r, -math.sin(ang) * vm, math.cos(ang) * vm])
        running = True
        while running:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False
            screen.fill((4, 5, 14))
            for s in stars:
                dx, dy = cx - s[0], cy - s[1]
                r2 = dx * dx + dy * dy + 220.0
                d = math.sqrt(r2)
                f = 22000.0 / r2
                s[2] += (dx / d) * f * 0.033
                s[3] += (dy / d) * f * 0.033
                s[0] += s[2] * 0.07
                s[1] += s[3] * 0.07
                pygame.draw.circle(screen, (56, 189, 248), (int(s[0]), int(s[1])), 2)
            pygame.draw.circle(screen, (0, 0, 0), (int(cx), int(cy)), 36)
            pygame.draw.circle(screen, (168, 85, 247), (int(cx), int(cy)), 38, 2)
            pygame.display.flip()
            clock.tick(60)
        pygame.quit()
