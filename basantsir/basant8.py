import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # Import for 3D plotting

# Create meshgrid
x = np.linspace(0, 10, 50)
y = np.linspace(0, 10, 50)
X, Y = np.meshgrid(x, y)

# Compute phi(d(T(x), T(y)))
Phi = (1/16) * (X - Y) ** 2

# 3D Plot
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection='3d')  # Create a 3D subplot

# Plot surface
surface = ax.plot_surface(X, Y, Phi, cmap="coolwarm", alpha=0.7)

# Labels and title
ax.set_xlabel(r"$x$", fontsize=12)
ax.set_ylabel(r"$y$", fontsize=12)
ax.set_zlabel(r"$\phi(d(T(x), T(y)))$", fontsize=12)
ax.set_title("3D Graph: Convergence of $\phi(d(T(x), T(y)))$", fontsize=14)

# Add a color bar
fig.colorbar(surface, ax=ax, shrink=0.5, aspect=5)

# Show plot
plt.show()