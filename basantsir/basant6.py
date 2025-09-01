import numpy as np
import matplotlib.pyplot as plt

# Define the distance function d and the contraction function F
def d(x, y):
    return np.abs(x - y)

def F(t):
    return t**2  # Example: F is a quadratic function

k = 0.5  # Contraction constant

# Define the range for x and y
x = np.linspace(0, 2, 100)
y = np.linspace(0, 2, 100)
X, Y = np.meshgrid(x, y)

# Calculate LHS and RHS of the inequality
LHS = d(X, Y)
RHS = k * F(d(X, Y))

# Graph-1: LHS = d(Tx, Ty)
fig = plt.figure(figsize=(10, 6))
ax1 = fig.add_subplot(131, projection='3d')
ax1.plot_surface(X, Y, LHS, cmap='viridis', edgecolor='k', alpha=0.8)
ax1.set_title('Graph-1: LHS = d(Tx, Ty)')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('d(Tx, Ty)')

# Graph-2: RHS = k.F(d(x, y))
ax2 = fig.add_subplot(132, projection='3d')
ax2.plot_surface(X, Y, RHS, cmap='plasma', edgecolor='k', alpha=0.8)
ax2.set_title('Graph-2: RHS = k.F(d(x, y))')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('k.F(d(x, y))')

plt.tight_layout()
plt.show()