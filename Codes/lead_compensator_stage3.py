import numpy as np
import matplotlib.pyplot as plt
import control as ct

# Define Laplace variable
s = ct.TransferFunction.s

# Plant
Gp = 1 / (s * (s + 1) * (s + 2))

# Uncompensated system
G1 = 2 * Gp

# Lead compensator
Gc = 5 * (s + 1) / (s + 5)

# Compensated system without cancellation
G2 = Gc * G1

# Reduced compensated system
G2_reduced = ct.minreal(G2)

print("Uncompensated Poles:", ct.poles(G1))
print("Uncompensated Zeros:", ct.zeros(G1))

print("\nCompensated Poles:", ct.poles(G2))
print("Compensated Zeros:", ct.zeros(G2))

# Root locus of uncompensated system
ct.root_locus_plot(G1)
plt.title("Root Locus - Uncompensated System")
plt.show()

# Root locus of compensated system
ct.root_locus_plot(G2)
plt.title("Root Locus - Lead Compensated System")
plt.show()