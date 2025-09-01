import numpy as np
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.pyplot as plt
# Time array
t = np.linspace(0, 10, 1000)

# Robotic Arm Motion Equations (Green’s Function effect)
x_t = np.exp(-0.2 * t) * np.cos(2 * np.pi * t)  # Position
omega_t = -0.2 * np.exp(-0.2 * t) * np.cos(2 * np.pi * t) - (2 * np.pi) * np.exp(-0.2 * t) * np.sin(2 * np.pi * t)  # Angular Velocity

# 3D Plot
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection='3d')

ax.plot(t, x_t, omega_t, label="3D Motion Path", color="r")

# Labels and title
ax.set_xlabel("Time (seconds)", fontsize=12)
ax.set_ylabel("Robotic Arm Position $x(t)$", fontsize=12)
ax.set_zlabel("Angular Velocity $\\omega(t)$", fontsize=12)
ax.set_title("3D Graph: Robotic Arm Motion Stability", fontsize=14)
ax.legend()
ax.grid(True)

# Show plot
plt.show()