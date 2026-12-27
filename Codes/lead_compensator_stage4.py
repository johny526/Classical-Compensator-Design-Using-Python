import control as ct
import numpy as np
import matplotlib.pyplot as plt

s = ct.TransferFunction.s

# Uncompensated plant
G = 2 / (s * (s + 1) * (s + 2))

# Lead compensator without exact cancellation
z = 1.1
p = 5

K = p / z

Gc = K * (s + z) / (s + p)

# Open-loop systems
G1 = G
G2 = Gc * G

# Closed-loop systems
T1 = ct.feedback(G1, 1)
T2 = ct.feedback(G2, 1)

print("Modified Lead Compensator:")
print(Gc)

print("\nCompensated Open-Loop System:")
print(G2)

print("\nCompensated Closed-Loop System:")
print(T2)

# Step response characteristics
info1 = ct.step_info(T1)
info2 = ct.step_info(T2)

print("\nUncompensated System:")
print("Rise Time:", info1["RiseTime"])
print("Settling Time:", info1["SettlingTime"])
print("Overshoot:", info1["Overshoot"])

print("\nModified Lead Compensated System:")
print("Rise Time:", info2["RiseTime"])
print("Settling Time:", info2["SettlingTime"])
print("Overshoot:", info2["Overshoot"])

# Stability margins
gm1, pm1, wpc1, wgc1 = ct.margin(G1)
gm2, pm2, wpc2, wgc2 = ct.margin(G2)

print("\nUncompensated Phase Margin:", pm1)
print("Modified Compensated Phase Margin:", pm2)

# Step response comparison
t = np.linspace(0, 30, 1000)

t1, y1 = ct.step_response(T1, T=t)
t2, y2 = ct.step_response(T2, T=t)

plt.figure(figsize=(9, 6))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Modified Lead Compensator")

plt.axhline(1, color="black", linestyle="--")

plt.title("Step Response Comparison")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.grid(True)
plt.legend()
plt.show()

# Bode plot of modified compensated system
ct.bode_plot(G2, dB=True, deg=True)
plt.show()

# Root locus without pole-zero cancellation
ct.root_locus_plot(G2, grid=False)
plt.title("Root Locus - Modified Lead Compensator")
plt.show()