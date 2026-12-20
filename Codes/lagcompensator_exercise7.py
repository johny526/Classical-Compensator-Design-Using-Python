
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# --------------------------------------------------
# 1. DEFINE THE UNCOMPENSATED PLANT
# --------------------------------------------------

s = ct.tf('s')

G = 1 / (s * (s + 1) * (s + 2))

print("\nUNCOMPENSATED PLANT")
print(G)

# --------------------------------------------------
# 2. SPECIFIED DESIGN REQUIREMENTS
# --------------------------------------------------

ess_required = 0.1
T = 50

# Uncompensated velocity error constant
Kv_uncompensated = 0.5

# Required velocity error constant
Kv_required = 1 / ess_required

# Calculate beta
beta = Kv_required / Kv_uncompensated

print("\nDESIGN SPECIFICATIONS")
print("Required ramp error =", ess_required)
print("Uncompensated Kv =", Kv_uncompensated)
print("Required Kv =", Kv_required)
print("Calculated beta =", beta)
print("Time constant T =", T)

# --------------------------------------------------
# 3. DESIGN LAG COMPENSATOR
# --------------------------------------------------

Gc = beta * (T * s + 1) / (beta * T * s + 1)

print("\nLAG COMPENSATOR")
print(Gc)

# --------------------------------------------------
# 4. COMPENSATED OPEN-LOOP SYSTEM
# --------------------------------------------------

G_comp = Gc * G

print("\nCOMPENSATED OPEN-LOOP SYSTEM")
print(G_comp)

# --------------------------------------------------
# 5. CLOSED-LOOP SYSTEMS
# --------------------------------------------------

T_uncomp = ct.feedback(G, 1)
T_comp = ct.feedback(G_comp, 1)

print("\nUNCOMPENSATED CLOSED-LOOP SYSTEM")
print(T_uncomp)

print("\nCOMPENSATED CLOSED-LOOP SYSTEM")
print(T_comp)

# --------------------------------------------------
# 6. POLES AND ZEROS
# --------------------------------------------------

print("\nPOLES AND ZEROS")

print("Uncompensated poles:", ct.poles(G))
print("Compensated open-loop poles:", ct.poles(G_comp))
print("Compensated open-loop zeros:", ct.zeros(G_comp))

# --------------------------------------------------
# 7. POLE-ZERO DIAGRAM
# --------------------------------------------------

poles_uncomp = ct.poles(G)
poles_comp = ct.poles(G_comp)
zeros_comp = ct.zeros(G_comp)

plt.figure(figsize=(9, 6))

plt.scatter(np.real(poles_uncomp),
            np.imag(poles_uncomp),
            marker='x', s=100, label='Uncompensated poles')

plt.scatter(np.real(poles_comp),
            np.imag(poles_comp),
            marker='x', s=100, label='Compensated poles')

plt.scatter(np.real(zeros_comp),
            np.imag(zeros_comp),
            marker='o', s=100, label='Compensator zero')

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")
plt.title("Pole-Zero Locations")
plt.grid()
plt.legend()
plt.show()

# --------------------------------------------------
# 8. BODE PLOT COMPARISON
# --------------------------------------------------

omega = np.logspace(-4, 1, 1500)

mag1, phase1, w1 = ct.frequency_response(G, omega)
mag2, phase2, w2 = ct.frequency_response(G_comp, omega)

mag1 = np.squeeze(mag1)
mag2 = np.squeeze(mag2)

phase1 = np.rad2deg(np.unwrap(np.squeeze(phase1)))
phase2 = np.rad2deg(np.unwrap(np.squeeze(phase2)))

plt.figure(figsize=(10, 8))

plt.subplot(2, 1, 1)

plt.semilogx(w1, 20 * np.log10(mag1),
             label="Uncompensated")

plt.semilogx(w2, 20 * np.log10(mag2),
             label="Lag compensated")

plt.ylabel("Magnitude (dB)")
plt.title("Open-Loop Bode Magnitude")
plt.grid(True, which='both')
plt.legend()

plt.subplot(2, 1, 2)

plt.semilogx(w1, phase1, label="Uncompensated")
plt.semilogx(w2, phase2, label="Lag compensated")

plt.xlabel("Frequency (rad/s)")
plt.ylabel("Phase (degrees)")
plt.title("Open-Loop Bode Phase")
plt.grid(True, which='both')
plt.legend()

plt.tight_layout()
plt.show()

# --------------------------------------------------
# 9. CLOSED-LOOP STEP RESPONSE
# --------------------------------------------------

time = np.linspace(0, 400, 4000)

t1, y1 = ct.step_response(T_uncomp, T=time)
t2, y2 = ct.step_response(T_comp, T=time)

plt.figure(figsize=(10, 6))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Lag compensated")

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Closed-Loop Unit Step Responses")
plt.grid()
plt.legend()
plt.show()

# --------------------------------------------------
# 10. STEP RESPONSE PERFORMANCE
# --------------------------------------------------

info1 = ct.step_info(T_uncomp, T=time)
info2 = ct.step_info(T_comp, T=time)

print("\nSTEP RESPONSE PERFORMANCE")

for name, info in [
    ("Uncompensated", info1),
    ("Compensated", info2)
]:
    print("\n", name)

    for key in [
        "RiseTime",
        "SettlingTime",
        "Overshoot",
        "Peak",
        "PeakTime",
        "SteadyStateValue"
    ]:
        print(key, ":", info[key])

# --------------------------------------------------
# 11. STABILITY MARGINS
# --------------------------------------------------

print("\nSTABILITY MARGINS")

for name, system in [
    ("Uncompensated", G),
    ("Compensated", G_comp)
]:

    gm, pm, wcg, wcp = ct.margin(system)

    print("\n", name)
    print("Gain Margin =", gm)
    print("Phase Margin =", pm)
    print("Gain Margin Frequency =", wcg)
    print("Phase Margin Frequency =", wcp)

# --------------------------------------------------
# 12. STEADY-STATE ERROR ANALYSIS
# --------------------------------------------------

Kv_compensated = beta * Kv_uncompensated

ess_uncompensated = 1 / Kv_uncompensated
ess_compensated = 1 / Kv_compensated

print("\nSTEADY-STATE ERROR ANALYSIS")

print("Uncompensated Kv =", Kv_uncompensated)
print("Compensated Kv =", Kv_compensated)

print("Uncompensated ramp error =", ess_uncompensated)
print("Compensated ramp error =", ess_compensated)

print("\nPROGRAM EXECUTION COMPLETED")
