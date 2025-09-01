import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Define parameters for the glucose-insulin model
a, b = 0.5, 0.3  # Decay rates for glucose and insulin
time = np.linspace(0, 10, 500)  # Time range

# Define Green's function for the system (homogeneous part solution)
def greens_function(t, a, b):
    return np.exp(-a * t) * np.cos(np.sqrt(max(b - a**2, 0)) * t)

# Define insulin function (example external influence)
def insulin_function(t):
    return np.sin(2 * np.pi * t / 5) + 1
# Define glucose concentration based on Green's function and insulin
def glucose_concentration(t, a, b):
    G = np.zeros_like(t)
    for i in range(len(t)):
        G[i] = np.trapz(greens_function(t[:i+1][::-1], a, b) * insulin_function(t[:i+1]), t[:i+1])
    return G

# Calculate insulin and glucose concentrations over time
insulin = insulin_function(time)
glucose = glucose_concentration(time, a, b)

# Create 3D plot
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Define the 3D axes
ax.plot(time, insulin, glucose, label='Glucose-Insulin Dynamics', color='blue')
ax.set_xlabel('Time (t)')
ax.set_ylabel('Insulin Concentration (I(t))')
ax.set_zlabel('Glucose Concentration (G(t))')

# Title and legend
ax.set_title('3D Visualization of Glucose-Insulin Dynamics')
ax.legend()

# Show plot
plt.show()

