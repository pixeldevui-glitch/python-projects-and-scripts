"""
Gray-Scott Reaction-Diffusion (Living Turing Coral Patterns)
Dependencies: pip install numpy pygame
"""

import numpy as np
import pygame

N = 160
SCALE = 4
DA, DB = 1.0, 0.5
FEED, KILL = 0.037, 0.060  # Mitosis Coral preset (try 0.0545, 0.062 or 0.029, 0.057)


def laplacian(grid: np.ndarray) -> np.ndarray:
    return (
        0.20 * (np.roll(grid, 1, 0) + np.roll(grid, -1, 0) + np.roll(grid, 1, 1) + np.roll(grid, -1, 1))
        + 0.05 * (
            np.roll(np.roll(grid, 1, 0), 1, 1)
            + np.roll(np.roll(grid, 1, 0), -1, 1)
            + np.roll(np.roll(grid, -1, 0), 1, 1)
            + np.roll(np.roll(grid, -1, 0), -1, 1)
        )
        - grid
    )


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((N * SCALE, N * SCALE))
    pygame.display.set_caption("Gray-Scott Turing Coral — PixelDev UI")
    clock = pygame.time.Clock()

    a = np.ones((N, N), dtype=np.float32)
    b = np.zeros((N, N), dtype=np.float32)

    # Seed 4 organic chemical drops
    for sx, sy, rad in [(80, 80, 8), (54, 62, 6), (106, 62, 6), (80, 110, 7)]:
        yy, xx = np.ogrid[:N, :N]
        mask = (xx - sx) ** 2 + (yy - sy) ** 2 <= rad ** 2
        a[mask] = 0.50
        b[mask] = 0.25

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        for _ in range(12):
            abb = a * b * b
            a = np.clip(a + (DA * laplacian(a) - abb + FEED * (1.0 - a)), 0.0, 1.0)
            b = np.clip(b + (DB * laplacian(b) + abb - (KILL + FEED) * b), 0.0, 1.0)

        val = np.clip((b - a * 0.12) * 2.5, 0.0, 1.0)
        rgb = np.zeros((N, N, 3), dtype=np.uint8)
        rgb[..., 0] = (4 + val * 200).astype(np.uint8)
        rgb[..., 1] = (14 + val * 220).astype(np.uint8)
        rgb[..., 2] = (24 + np.sqrt(val) * 195).astype(np.uint8)

        surf = pygame.surfarray.make_surface(np.transpose(rgb, (1, 0, 2)))
        screen.blit(pygame.transform.smoothscale(surf, (N * SCALE, N * SCALE)), (0, 0))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
