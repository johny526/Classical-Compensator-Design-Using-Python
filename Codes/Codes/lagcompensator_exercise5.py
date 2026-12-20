
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# ==========================================
# 1. Define the plant
# ==========================================

s = ct.tf('s')

G = 1 / (s * (s + 1) * (s + 2))

# ==========================================
# 2. Design lag compensator
# ==========================================
beta = 10
T = 50

Gc = (s + 0.02) / (s + 0.002)

# Compensated open-loop transfer function
G_comp = Gc * G

# ==========================================
# 3. Closed-loop transfer functions
# ==========================================

T_uncomp = ct.feedback(G, 1)
T_comp = ct.feedback(G_comp, 1)

# ==========================================
# 4. Display transfer functions
# ==========================================

print("\nUNCOMPENSATED PLANT")
print(G)

print("\nLAG COMPENSATOR")
print(Gc)

print("\nCOMPENSATED OPEN-LOOP SYSTEM")
print(G_comp)

print("\nUNCOMPENSATED CLOSED-LOOP SYSTEM")
print(T_uncomp)

print("\nCOMPENSATED CLOSED-LOOP SYSTEM")
print(T_comp)

# ==========================================
# 5. Velocity error constants
# ==========================================

Kv_uncomp = 0.5
Kv_comp = beta * Kv_uncomp

ess_uncomp = 1 / Kv_uncomp
ess_comp = 1 / Kv_comp

print("\nSTEADY-STATE ERROR ANALYSIS")

print("Uncompensated Kv =", Kv_uncomp)
print("Compensated Kv   =", Kv_comp)

print("Uncompensated ramp error =", ess_uncomp)
print("Compensated ramp error   =", ess_comp)

# ==========================================
# 6. Pole-zero diagrams
# ==========================================

plt.figure(figsize=(10, 5))

ct.pzmap(G, plot=True, title="Uncompensated Plant")
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 5))

ct.pzmap(G_comp, plot=True, title="Compensated Open-Loop System")
plt.grid(True)
plt.show()

# ==========================================
# 7. Open-loop Bode plots
# ==========================================

plt.figure(figsize=(10, 7))

ct.bode_plot(G, dB=True, Hz=False)
plt.suptitle("Uncompensated Open-Loop Bode Plot")
plt.show()

plt.figure(figsize=(10, 7))

ct.bode_plot(G_comp, dB=True, Hz=False)
plt.suptitle("Compensated Open-Loop Bode Plot")
plt.show()

# ==========================================
# 8. Closed-loop step responses
# ==========================================

t = np.linspace(0, 160, 4000)

t1, y1 = ct.step_response(T_uncomp, T=t)
t2, y2 = ct.step_response(T_comp, T=t)

plt.figure(figsize=(10, 5))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Lag Compensated")

plt.title("Closed-Loop Unit Step Responses")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()
plt.show()

# ==========================================
# 9. Performance characteristics
# ==========================================

info_uncomp = ct.step_info(T_uncomp)
info_comp = ct.step_info(T_comp)

print("\nSTEP RESPONSE PERFORMANCE")

print("\nUncompensated System")
for key, value in info_uncomp.items():
    print(key, ":", value)

print("\nCompensated System")
for key, value in info_comp.items():
    print(key, ":", value)

# ==========================================
# 10. Stability margins
# ==========================================

gm1, pm1, sm1, wpc1, wgc1, wms1 = ct.stability_margins(G)

gm2, pm2, sm2, wpc2, wgc2, wms2 = ct.stability_margins(G_comp)

print("\nSTABILITY MARGINS")

print("\nUncompensated System")
print("Gain Margin:", gm1)
print("Phase Margin:", pm1)
print("Gain crossover frequency:", wgc1)

print("\nCompensated System")
print("Gain Margin:", gm2)
print("Phase Margin:", pm2)
print("Gain crossover frequency:", wgc2)
