import matplotlib.pyplot as plt
import numpy as np
import math

import matplotlib.animation as animation


fig, ax = plt.subplots()
step = 0.1
plot_width = 10
t = np.arange(0, 10, step)
z = np.sin(t)
max_z = np.max(z)
min_z = np.min(z)


line2 = ax.plot(t[0], z[0], label=f'x = sin(t)')[0]
ax.set(xlim=[0, 10], ylim=[min_z - abs(min_z) * 0.4, max_z + abs(max_z) * 0.4], xlabel='t [s]', ylabel='x [m]')
ax.legend()

def update(frame):
    global t, z, min_z, max_z
    max_z = max(max_z, z[-1])
    min_z = min(min_z, z[-1])
    ax.set(xlim=[t[0], t[-1]], ylim=[min_z - abs(min_z) * 0.4, max_z + abs(max_z) * 0.4], xlabel='Time [s]', ylabel='Z [m]')
    line2.set_xdata(t)
    line2.set_ydata(z)
    t += step
    z[:-1] = z[1:]
    z[-1] = math.sin(t[-1])
    return line2


ani = animation.FuncAnimation(fig=fig, func=update, interval=5, cache_frame_data=False)
plt.show()