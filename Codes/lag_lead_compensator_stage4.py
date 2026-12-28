import numpy as np
import control as ct

# Define Laplace variable
s = ct.TransferFunction.s

# Plant transfer function
Gp = 1 / (s * (s + 1) * (s + 2))

# Lead compensator
Gc_lead = (s + 1) / (s + 4)

# Lag compensator
Gc_lag = (s + 0.2) / (s + 0.05)

# Lag-Lead compensator
Gc = 2 * Gc_lead * Gc_lag

# Open-loop systems
G_uncomp = Gp
G_comp = Gc * Gp

# Uncompensated stability margins
gm1, pm1, wpc1, wgc1 = ct.margin(G_uncomp)

# Compensated stability margins
gm2, pm2, wpc2, wgc2 = ct.margin(G_comp)

# Convert gain margin to dB
gm1_db = 20 * np.log10(gm1)
gm2_db = 20 * np.log10(gm2)

# Display results
print("\nUNCOMPENSATED SYSTEM")
print("--------------------------------")

print(f"Gain Margin = {gm1:.4f}")
print(f"Gain Margin (dB) = {gm1_db:.4f}")
print(f"Phase Margin = {pm1:.4f} degrees")
print(f"Phase Crossover Frequency = {wpc1:.4f} rad/s")
print(f"Gain Crossover Frequency = {wgc1:.4f} rad/s")

print("\nLAG-LEAD COMPENSATED SYSTEM")
print("--------------------------------")

print(f"Gain Margin = {gm2:.4f}")
print(f"Gain Margin (dB) = {gm2_db:.4f}")
print(f"Phase Margin = {pm2:.4f} degrees")
print(f"Phase Crossover Frequency = {wpc2:.4f} rad/s")
print(f"Gain Crossover Frequency = {wgc2:.4f} rad/s")