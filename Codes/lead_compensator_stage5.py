import control as ct
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

s = ct.TransferFunction.s

# Uncompensated plant
G = 2 / (s * (s + 1) * (s + 2))

# Design specifications
desired_pm = 50
safety_allowance = 2
design_pm = desired_pm + safety_allowance

# Function to calculate alpha at a given frequency
def calculate_alpha(w):
    Gjw = complex(ct.evalfr(G, 1j * w))
    return 1 / abs(Gjw) ** 2


# Phase margin equation
def phase_equation(w):
    Gjw = complex(ct.evalfr(G, 1j * w))

    plant_phase = np.degrees(np.angle(Gjw))
    plant_pm = 180 + plant_phase

    alpha = calculate_alpha(w)

    phi_max = np.degrees(
        np.arcsin((alpha - 1) / (alpha + 1))
    )

    return plant_pm + phi_max - design_pm


# Calculate new gain crossover frequency
wc = brentq(phase_equation, 0.75, 1.5)

# Calculate lead compensator parameters
alpha = calculate_alpha(wc)

z = wc / np.sqrt(alpha)
p = wc * np.sqrt(alpha)

K = p / z

# Lead compensator
Gc = K * (s + z) / (s + p)

# Compensated open-loop system
G2 = Gc * G

# Closed-loop systems
T1 = ct.feedback(G, 1)
T2 = ct.feedback(G2, 1)

print("LEAD COMPENSATOR DESIGN")

print("\nDesired Phase Margin:", desired_pm)
print("Design Phase Margin:", design_pm)

print("\nCalculated Parameters:")
print("Gain Crossover Frequency:", wc)
print("Alpha:", alpha)
print("Compensator Zero:", -z)
print("Compensator Pole:", -p)
print("Compensator Gain:", K)

print("\nLead Compensator:")
print(Gc)

# Stability margins
gm1, pm1, wpc1, wgc1 = ct.margin(G)
gm2, pm2, wpc2, wgc2 = ct.margin(G2)

print("\nUncompensated Phase Margin:", pm1)
print("Compensated Phase Margin:", pm2)

print("Uncompensated Gain Crossover:", wgc1)
print("Compensated Gain Crossover:", wgc2)

# Step response characteristics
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

# Step response comparison
t = np.linspace(0, 30, 1000)

t1, y1 = ct.step_response(T1, T=t)
t2, y2 = ct.step_response(T2, T=t)

plt.figure(figsize=(9, 6))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Designed Lead Compensator")

plt.axhline(1, color="black", linestyle="--")

plt.title("Step Response Comparison")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.grid(True)
plt.legend()
plt.show()

# Bode plot
ct.bode_plot(G2, dB=True, deg=True)
plt.show()

# Root locus
ct.root_locus_plot(G2, grid=False)
plt.title("Root Locus - Designed Lead Compensator")
plt.show()