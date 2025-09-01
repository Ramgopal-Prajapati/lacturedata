import numpy as np
import matplotlib.pyplot as plt

# Time array from 0 to 10 seconds
t = np.linspace(0, 10, 1000)

# Simulating robotic arm motion using a decaying sinusoidal function
#(Green’s Function effect)
x_t = np.exp(-0.2 * t) * np.cos(2 * np.pi * t)

# Plotting the graph
plt.figure(figsize=(8, 5))
plt.plot(t, x_t, label=r"$x(t) = e^{-0.2t} \cos(2\pi t)$", color="b")

# Labels and title
plt.xlabel("Time (seconds)", fontsize=12)
plt.ylabel("Robotic Arm Position $x(t)$", fontsize=12)
plt.title("2D Graph: Fixed Point Stability in Robotic Motion", fontsize=14)
plt.axhline(0, color="black", linewidth=0.5)
plt.axvline(0, color="black", linewidth=0.5)
plt.legend()
plt.grid(True)

# Show plot
plt.show()

