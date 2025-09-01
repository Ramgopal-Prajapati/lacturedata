import numpy as np
import matplotlib.pyplot as plt

# Parameters
num_individuals = 5  # Number of nodes in the graph (people in social network)
num_iterations = 20   # Number of time steps
alpha = 0.6  # Influence factor (higher means opinions change faster)

# Initial opinions (random values between 0 and 1)
opinions = np.random.rand(num_individuals, num_iterations)

# Simulating opinion updates over time using weighted averaging
for t in range(1, num_iterations):
    for i in range(num_individuals):
        neighbors = [j for j in range(num_individuals) if j != i]  # All other nodes are neighbors
        weights = np.random.rand(len(neighbors))  # Random influence weights
        weights /= np.sum(weights)  # Normalize weights to sum to 1

        # Update opinion based on neighbors
        opinions[i, t] = alpha * opinions[i, t-1] + (1 - alpha) * np.sum(weights * opinions[neighbors, t-1])

# Plotting the 2D graph
plt.figure(figsize=(8, 6))
for i in range(num_individuals):
    plt.plot(range(num_iterations), opinions[i, :], marker='o', linestyle='-', label=f'Individual {i+1}')

plt.xlabel("Iterations (Time Steps)")
plt.ylabel("Opinion Value")
plt.title("Opinion Convergence in a Social Network")
plt.legend()
plt.grid(True)
plt.show()