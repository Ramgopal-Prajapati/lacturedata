import numpy as np
import matplotlib.pyplot as plt

# Define x values
x = np.linspace(0, 10, 100)

# Function T(x)
T_x = x / 4 + 2

# Identity function for fixed points
identity_x = x

# Plot
plt.figure(figsize=(8, 5))
plt.plot(x, T_x, label=r"$T(x) = \frac{x}{4} + 2$", color="r", linewidth=2)
plt.plot(x, identity_x, label=r"$x = T(x)$ (Fixed Points)", color="b",
linestyle="dashed", linewidth=2)
plt.scatter(8/3, 8/3, color="black", label="Fixed Point $x^* =\frac{8}{3}$", zorder=3)

# Labels and title
plt.xlabel(r"$x$", fontsize=12)
plt.ylabel(r"$T(x)$", fontsize=12)
plt.title("2D Graph: Fixed Point of $T(x)$", fontsize=14)
plt.legend()
plt.grid(True)

# Show plot
plt.show()

