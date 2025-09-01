import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Define the parameters
a = 0.5  # Glucose decay rate
b = 0.3  # Insulin decay rate

# Define the Green's function (simplified)
def greens_function(t, s):
    return np.exp(-a * (t - s)) * (t >= s)

# Define the insulin effect function (nonlinear response)
def insulin_effect(I):
    return 1 / (1 + np.exp(-I))

# Generate the grid for glucose (G) and insulin (I) levels
t = np.linspace(0, 10, 50)  # Time
s = np.linspace(0, 10, 50)  # Input time
T, S = np.meshgrid(t, s)

# Define a sample insulin function over time
I_values = 2 * np.sin(S / 2) + 3  # Example insulin function

# Compute the glucose response using the Green's function
G_values = greens_function(T, S) * insulin_effect(I_values)

# Plotting the 3D graph
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the surface with color mapping and shading
surf = ax.plot_surface(T, S, G_values, cmap='viridis', edgecolor='k', alpha=0.8)

# Adding labels and title
ax.set_title("3D Visualization of Glucose-Insulin Dynamics", fontsize=16)
ax.set_xlabel("Time (t)", fontsize=12)
ax.set_ylabel("Insulin Concentration (I(t))", fontsize=12)
ax.set_zlabel("Glucose Concentration (G)", fontsize=12)

# Add a color bar
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=10, label="Glucose Response")

# Show the plot
plt.show()
