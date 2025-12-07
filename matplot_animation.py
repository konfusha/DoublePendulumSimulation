import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
from physic_models import DoublePendulum


STEP = 0.01
END = 100
THETA1_0 = np.pi / 2
THETA2_0 = np.pi / 2
M1 = 1
M2 = 1
L1 = 1
L2 = 1
G = 9.81
SCALE = 100


pendulum = DoublePendulum(M1, M2, L1, L2, G)
t, theta1, theta2, coords = pendulum.get_coords(THETA1_0, THETA2_0, END, STEP)


fig, ax = plt.subplots()
ax.set(xlim=[0, (L1+L2)*2.2], ylim=[0, (L1+L2)*2.2])
ax.invert_yaxis()
center = (L1 + L2) * 1.1

bar1, = ax.plot([center, center + coords[0][0]], [center, center - coords[0][1]], 'k')
bar2, = ax.plot([center + coords[0][0], center + coords[0][2]], [center - coords[0][1], center - coords[0][3]], 'k')
point0, = ax.plot([center], [center], 'ko', markersize=8)
point1, = ax.plot([center + coords[0][0]], [center - coords[0][1]], 'ro', markersize=8, label=f'{M1} kg')
point2, = ax.plot([center + coords[0][2]], [center - coords[0][3]], 'bo', markersize=8, label=f'{M2} kg')
trajectory1, = ax.plot([], [], 'r')
trajectory2, = ax.plot([], [], 'b')
ax.set_title('Double pendulum')
legend = ax.legend(loc='upper left')
legend.set_title('time: 0s')
legend_title = legend.get_title()

def update(frame):
    trajectory1.set_data([center + x[0] for x in coords[max(0, frame-100):frame]], [center - x[1] for x in coords[max(0, frame-100):frame]])
    trajectory2.set_data([center + x[2] for x in coords[max(0, frame-100):frame]], [center - x[3] for x in coords[max(0, frame-100):frame]])
    bar1.set_data([center, center + coords[frame][0]], [center, center - coords[frame][1]])
    bar2.set_data([center + coords[frame][0], center + coords[frame][2]], [center - coords[frame][1], center - coords[frame][3]])
    point1.set_data([center + coords[frame][0]], [center - coords[frame][1]])
    point2.set_data([center + coords[frame][2]], [center - coords[frame][3]])
    legend.set_title(f'simulation time: {frame * STEP:.2f} S')
    return bar1, bar2, point1, point2, trajectory1, trajectory2, legend


anim = animation.FuncAnimation(fig, update, frames=int(END/STEP), interval=1, blit=True)
plt.show()