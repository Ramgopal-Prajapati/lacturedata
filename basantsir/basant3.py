import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Step 1: Nonlinear Differential Equation Representation
t = np.linspace(0, 10, 100)
y = np.sin(t)  # Example trajectory
dy_dt = np.cos(t)  # Example derivative

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(t, y, label='y(t)', color='blue')
plt.plot(t, dy_dt, label="y'(t)", color='red')
plt.title('Nonlinear Differential Equation Dynamics')
plt.xlabel('Time (t)')
plt.ylabel('State Variables')
plt.legend()
plt.grid()

# Step 2: Cost Functional Visualization
Y, DY = np.meshgrid(np.linspace(-2, 2, 100), np.linspace(-2, 2, 100))
J = Y**2 + 0.1 * DY**2  # Example cost functional

ax = plt.subplot(1, 2, 2, projection='3d')
ax.plot_surface(Y, DY, J, cmap='viridis', alpha=0.7)
ax.set_title('Cost Functional J[y]')
ax.set_xlabel('y(t)')
ax.set_ylabel("y'(t)")
ax.set_zlabel('Cost J[y]')
plt.show()

# Step 3: Fixed Point Mapping Visualization
# Example fixed point mapping
def T(y):
    return 0.9 * y  # Simple contraction mapping for illustration

y_values = np.linspace(-2, 2, 100)
T_values = T(y_values)

plt.figure(figsize=(8, 6))
plt.plot(y_values, T_values, label='T[y]', color='green')
plt.plot(y_values, y_values, label='y', color='blue', linestyle='--')
plt.title('Fixed Point Mapping')
plt.xlabel('y')
plt.ylabel('T[y]')
plt.axhline(0, color='black', lw=0.5, ls='--')
plt.axvline(0, color='black', lw=0.5, ls='--')
plt.legend()
plt.grid()
plt.show()
