# Reimport necessary libraries after the reset
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Define the parameters
a = 0.5  # Glucose decay rate
b = 0.3  # Insulin decay rate

# Define time and insulin concentration arrays
t = np.linspace(0, 10, 50)  # Time (t)
I = np.linspace(0, 5, 50)  # Insulin concentration (I)

T, I_grid = np.meshgrid(t, I)  # Create a grid

# Define a simplified glucose-insulin relationship
def glucose_concentration(t, I):
    return np.exp(-a * t) * (1 + b * I)

# Calculate glucose concentration (G)
G = glucose_concentration(T, I_grid)

# Create the 3D plot
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the surface with color mapping
surf = ax.plot_surface(T, I_grid, G, cmap='plasma', edgecolor='k', alpha=0.8)

# Adding labels and title
ax.set_title("3D Visualization of Glucose-Insulin Dynamics", fontsize=16)
ax.set_xlabel("Time (t)", fontsize=12)
ax.set_ylabel("Insulin Concentration  (I(t)) ", fontsize=12)
ax.set_zlabel("Glucose Concentration (G(t))", fontsize=12)

# Add a color bar for the surface
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10, label="Glucose Concentration")

# Show the plot
plt.show()
