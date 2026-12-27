import matplotlib.pyplot as plt
import control as ct

# Define Laplace variable
s = ct.TransferFunction.s

# Define the plant
Gp = 1 / (s * (s + 1) * (s + 2))

# Compensator gain
Kc = 2

# Lead compensator parameters
z1 = 1
p1 = 4

# Lag compensator parameters
z2 = 0.2
p2 = 0.05

# Lead compensator
Gc_lead = (s + z1) / (s + p1)

# Lag compensator
Gc_lag = (s + z2) / (s + p2)

# Lag-Lead compensator
Gc = Kc * Gc_lead * Gc_lag

# Compensated open-loop system
G = Gc * Gp

print("Plant Transfer Function:")
print(Gp)

print("Lead Compensator:")
print(Gc_lead)

print("Lag Compensator:")
print(Gc_lag)

print("Lag-Lead Compensator:")
print(Gc)

print("Compensated Open-Loop System:")
print(G)

# Pole-zero map of the compensator
ct.pole_zero_plot(Gc, grid=False)

plt.title("Pole-Zero Plot of Lag-Lead Compensator")
plt.show()