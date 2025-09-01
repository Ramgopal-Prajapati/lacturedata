

# # import numpy as np
# import matplotlib.pyplot as plt
# # from scipy.integrate import solve_ivp

# # # Define parameters
# # a, b, c, d = 0.1, 0.1, 0.1, 0.1
# # k1, k2 = 0.5, 0.5

# # # Define the system of differential equations
# # def glucose_insulin(t, y):
# #     G, dG, I, dI = y
# #     ddG = k1 * I - a * dG - b * G
# #     ddI = k2 * G - c * dI - d * I
# #     return [dG, ddG, dI, ddI]

# # # Initial conditions
# # G0, dG0, I0, dI0 = 10, 0, 5, 0

# # # Time span
# # t_span = [0, 100]

# # # Solve the system of differential equations
# # sol = solve_ivp(glucose_insulin, t_span, [G0, dG0, I0, dI0], t_eval=np.linspace(0, 100, 1000))

# # # Plot the results
# # plt.figure(figsize=(12, 6))
# # plt.plot(sol.t, sol.y[0], label='Glucose Concentration (G)')
# # plt.plot(sol.t, sol.y[2], label='Insulin Concentration (I)')
# # plt.xlabel('Time')
# # plt.ylabel('Concentration')
# # plt.title('Glucose-Insulin Dynamics')
# # plt.legend()
# # plt.grid(True)
# # plt.show()


# # name =input("Enter your name ")
# # age =int(input("Enter your age "))
# # roll=int(input("Enter your Age"))

# # print()
# # print()
# # print()
# # print("********** Welcome dear User ******/")
# # print("Your name is :",name)
# # print("Your age is :",age,"  and")
# # print("Your Roll number is :",roll)
# # print("       Enjoy the Day")
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.integrate import solve_ivp








# # Define parameters
# a, b, c, d = 0.1, 0.1, 0.1, 0.1
# k1, k2 = 0.5, 0.5

# # Define the system of differential equations
# def glucose_insulin(t, y):
#     G, dG, I, dI = y
#     ddG = k1 * I - a * dG - b * G
#     ddI = k2 * G - c * dI - d * I
#     return [dG, ddG, dI, ddI]

# # Initial conditions
# G0, dG0, I0, dI0 = 10, 0, 5, 0

# # Time span
# t_span = [0, 100]

# # Solve the system of differential equations
# sol = solve_ivp(glucose_insulin, t_span, [G0, dG0, I0, dI0], t_eval=np.linspace(0, 100, 1000))

# # Plot the results
# plt.figure(figsize=(12, 6))
# plt.plot(sol.t, sol.y[0], label='Glucose Concentration (G)')
# plt.plot(sol.t, sol.y[2], label='Insulin Concentration (I)')
# plt.xlabel('Time')
# plt.ylabel('Concentration')
# plt.title('Glucose-Insulin Dynamics')
# plt.legend()
# plt.grid(True)
# plt.show()



import matplotlib.pyplot as plt

iterations = list(range(10))
x_n = [10, 5, 2.5, 1.25, 0.625, 0.3125, 0.15625, 0.078125, 0.0390625, 0.01953125]

# Create the plot
plt.figure(figsize=(15, 8))
plt.plot(iterations, x_n, marker='o', label='Sequence $\{x_n\}$ Converging to Fixed Point')

# Add labels and title
plt.xlabel('Iteration (n)')
plt.ylabel('x_n')
plt.title('Convergence of the Sequence $\{x_n\}$ to the Fixed Point')
plt.grid(True)
plt.legend(loc='upper right')

# Show the plot
plt.show()
