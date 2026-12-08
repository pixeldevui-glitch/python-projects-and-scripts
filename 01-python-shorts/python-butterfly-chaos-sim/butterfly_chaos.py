"""
Chaos Theory Butterfly Effect Simulator (Double Pendulum 0.001° Apart)
Run: pip install matplotlib && python butterfly_chaos.py
"""
import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def step_pendulum(state, dt=0.025):
    g, m1, m2, L1, L2 = 9.81, 1.0, 1.0, 1.0, 1.0
    a1, a2, v1, v2 = state

    n1 = -g * (2 * m1 + m2) * math.sin(a1)
    n2 = -m2 * g * math.sin(a1 - 2 * a2)
    n3 = -2 * math.sin(a1 - a2) * m2 * (v2**2 * L2 + v1**2 * L1 * math.cos(a1 - a2))
    acc1 = (n1 + n2 + n3) / (L1 * (2 * m1 + m2 - m2 * math.cos(2 * a1 - 2 * a2)))

    m_num = 2 * math.sin(a1 - a2) * (
        v1**2 * L1 * (m1 + m2) + g * (m1 + m2) * math.cos(a1) + v2**2 * L2 * m2 * math.cos(a1 - a2)
    )
    acc2 = m_num / (L2 * (2 * m1 + m2 - m2 * math.cos(2 * a1 - 2 * a2)))

    v1 += acc1 * dt
    v2 += acc2 * dt
    return [a1 + v1 * dt, a2 + v2 * dt, v1, v2]


def coords(a1, a2):
    x1, y1 = math.sin(a1), -math.cos(a1)
    return x1, y1, x1 + math.sin(a2), y1 - math.cos(a2)


if __name__ == "__main__":
    s1 = [math.radians(122.000), math.radians(128.0), 0.0, 0.0]
    s2 = [math.radians(122.001), math.radians(128.0), 0.0, 0.0]
    t1x, t1y, t2x, t2y = [], [], [], []

    fig, ax = plt.subplots(figsize=(6, 6), facecolor="#02080a")
    ax.set_facecolor("#02080a")
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)
    ax.axis("off")

    line1, = ax.plot([], [], color="#38bdf8", lw=2)
    line2, = ax.plot([], [], color="#f43f5e", lw=2)

    def update(_):
        nonlocal s1, s2
        s1 = step_pendulum(s1)
        s2 = step_pendulum(s2)
        _, _, x1, y1 = coords(s1[0], s1[1])
        _, _, x2, y2 = coords(s2[0], s2[1])
        t1x.append(x1); t1y.append(y1)
        t2x.append(x2); t2y.append(y2)
        line1.set_data(t1x[-120:], t1y[-120:])
        line2.set_data(t2x[-120:], t2y[-120:])
        return line1, line2

    anim = FuncAnimation(fig, update, frames=400, interval=25, blit=True)
    plt.show()
