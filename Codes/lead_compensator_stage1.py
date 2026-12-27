import numpy as np
import matplotlib.pyplot as plt
import control as ct

# Define the Laplace variable
s = ct.TransferFunction.s

# Define the plant
Gp = 1 / (s * (s + 1) * (s + 2))

# Open-loop gain
K = 2

# Uncompensated open-loop system
G = K * Gp

# Closed-loop system with unity feedback
T = ct.feedback(G, 1)

print("Uncompensated Open-Loop Transfer Function:")
print(G)

print("Closed-Loop Transfer Function:")
print(T)

# Poles and zeros
print("Open-loop poles:", ct.poles(G))
print("Open-loop zeros:", ct.zeros(G))

print("Closed-loop poles:", ct.poles(T))

# Step response
time = np.linspace(0, 30, 1000)

t, y = ct.step_response(T, time)

plt.figure(figsize=(8, 5))
plt.plot(t, y, label="Uncompensated system")
plt.axhline(1, color="black", linestyle="--")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Uncompensated Closed-Loop Step Response")
plt.grid(True)
plt.legend()
plt.show()
# Step response characteristics
info = ct.step_info(T)

print("\nStep Response Characteristics:")
print("Rise Time:", info["RiseTime"])
print("Settling Time:", info["SettlingTime"])
print("Overshoot:", info["Overshoot"])
print("Steady-State Value:", info["SteadyStateValue"])

# Stability margins
gm, pm, wcg, wcp = ct.margin(G)

print("\nStability Margins:")
print("Gain Margin:", gm)
print("Phase Margin:", pm)
print("Phase Crossover Frequency:", wcg)
print("Gain Crossover Frequency:", wcp)

# Bode plot
ct.bode_plot(G, dB=True, deg=True)
plt.show()

# Root locus
ct.root_locus_plot(G)
plt.grid(True)
plt.show()