import numpy as np
import matplotlib.pyplot as plt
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

# Closed-loop systems with unity feedback
T_uncomp = ct.feedback(G_uncomp, 1)
T_comp = ct.feedback(G_comp, 1)

# Time vector
t = np.linspace(0, 100, 5000)

# Step responses
t1, y1 = ct.step_response(T_uncomp, T=t)
t2, y2 = ct.step_response(T_comp, T=t)

# Plot step responses
plt.figure(figsize=(10, 6))

plt.plot(t1, y1, label="Uncompensated System")
plt.plot(t2, y2, label="Lag-Lead Compensated System")

plt.axhline(1, color="black", linestyle="--", label="Reference")

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Closed-Loop Step Response Comparison")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Performance parameters
info_uncomp = ct.step_info(T_uncomp, timepts=t)
info_comp = ct.step_info(T_comp, timepts=t)

print("\nUNCOMPENSATED SYSTEM")
print("-----------------------------")

print("Rise Time:", info_uncomp["RiseTime"])
print("Settling Time:", info_uncomp["SettlingTime"])
print("Peak Time:", info_uncomp["PeakTime"])
print("Overshoot:", info_uncomp["Overshoot"], "%")
print("Steady-State Error:", abs(1 - y1[-1]))

print("\nLAG-LEAD COMPENSATED SYSTEM")
print("-----------------------------")

print("Rise Time:", info_comp["RiseTime"])
print("Settling Time:", info_comp["SettlingTime"])
print("Peak Time:", info_comp["PeakTime"])
print("Overshoot:", info_comp["Overshoot"], "%")
print("Steady-State Error:", abs(1 - y2[-1]))