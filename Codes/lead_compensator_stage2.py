import numpy as np
import matplotlib.pyplot as plt
import control as ct

# Define Laplace variable
s = ct.TransferFunction.s

# Plant
Gp = 1 / (s * (s + 1) * (s + 2))

# Gain
K = 2

# Uncompensated system
G1 = K * Gp
T1 = ct.feedback(G1, 1)

# Lead compensator
z = 1
p = 5
Kc = 5

Gc = Kc * (s + z) / (s + p)

print("Lead Compensator:")
print(Gc)

# Compensated open-loop system
G2 = ct.minreal(Gc * G1)

# Compensated closed-loop system
T2 = ct.feedback(G2, 1)

print("Compensated Open-Loop System:")
print(G2)

print("Compensated Closed-Loop System:")
print(T2)

# Performance comparison
info1 = ct.step_info(T1)
info2 = ct.step_info(T2)

print("\nUncompensated System:")
print("Rise Time:", info1["RiseTime"])
print("Settling Time:", info1["SettlingTime"])
print("Overshoot:", info1["Overshoot"])

print("\nCompensated System:")
print("Rise Time:", info2["RiseTime"])
print("Settling Time:", info2["SettlingTime"])
print("Overshoot:", info2["Overshoot"])

# Stability margins
gm1, pm1, wcg1, wcp1 = ct.margin(G1)
gm2, pm2, wcg2, wcp2 = ct.margin(G2)

print("\nUncompensated Phase Margin:", pm1)
print("Compensated Phase Margin:", pm2)

print("Uncompensated Gain Margin:", gm1)
print("Compensated Gain Margin:", gm2)

# Step response comparison
t = np.linspace(0, 30, 2000)

t1, y1 = ct.step_response(T1, t)
t2, y2 = ct.step_response(T2, t)

plt.figure(figsize=(8, 5))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Lead compensated")

plt.axhline(1, color="black", linestyle="--")

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Step Response Comparison")
plt.grid(True)
plt.legend()
plt.show()
# Bode plot of Lead compensator
omega = np.logspace(-2, 2, 1000)

ct.bode_plot(
    Gc,
    omega,
    dB=True,
    deg=True
)

plt.show()

# Calculate maximum phase lead
alpha = z / p

phi_max = np.degrees(
    np.arcsin((1 - alpha) / (1 + alpha))
)

omega_max = np.sqrt(z * p)

print("\nMaximum Phase Lead:", phi_max)
print("Frequency of Maximum Phase Lead:", omega_max)
# Frequency response
response1 = ct.frequency_response(G1, omega)
response2 = ct.frequency_response(G2, omega)

# Magnitude in dB
mag1 = 20 * np.log10(response1.magnitude)
mag2 = 20 * np.log10(response2.magnitude)

# Phase in degrees
phase1 = np.degrees(
    np.unwrap(response1.phase)
)

phase2 = np.degrees(
    np.unwrap(response2.phase)
)

# Bode plot comparison
plt.figure(figsize=(8, 8))

plt.subplot(2, 1, 1)

plt.semilogx(
    omega, mag1, label="Uncompensated"
)

plt.semilogx(
    omega, mag2, label="Lead compensated"
)

plt.axhline(0, color="black", linestyle="--")

plt.ylabel("Magnitude (dB)")
plt.title("Bode Plot Comparison")
plt.grid(True, which="both")
plt.legend()

plt.subplot(2, 1, 2)

plt.semilogx(
    omega, phase1, label="Uncompensated"
)

plt.semilogx(
    omega, phase2, label="Lead compensated"
)

plt.axhline(-180, color="black", linestyle="--")

plt.xlabel("Frequency (rad/s)")
plt.ylabel("Phase (degrees)")
plt.grid(True, which="both")
plt.legend()

plt.tight_layout()
plt.show()