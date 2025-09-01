import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Parameters for the graph
k = 0.5  # Contraction constant
x = np.linspace(0, 10, 100)
y = np.linspace(0, 10, 100)
X, Y = np.meshgrid(x, y)

# Fixed Point Convergence function
Z = k ** (X + Y)

# 3D Plot
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='k', alpha=0.7)

# Labels and Title
ax.set_xlabel('Iteration (Xn)')
ax.set_ylabel('Initial Value (X)')
ax.set_zlabel('Convergence |x_n - x*|')
ax.set_title('Fixed Point Convergence')

# Color bar for reference
fig.colorbar(surf, shrink=0.5, aspect=5)

plt.show()