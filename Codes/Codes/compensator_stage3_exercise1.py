
import numpy as np
import matplotlib.pyplot as plt
import control as ct

print("=" * 65)
print("STAGE 3 - EXERCISE 1")
print("CONSTRUCTION AND ANALYSIS OF LAG COMPENSATOR")
print("=" * 65)

# --------------------------------------------------
# 1. PLANT TRANSFER FUNCTION
# --------------------------------------------------

s = ct.TransferFunction.s

G = 1 / (s * (s + 2))

print("\nPLANT TRANSFER FUNCTION")
print("-" * 50)
print(G)

# --------------------------------------------------
# 2. LAG COMPENSATOR PARAMETERS
# --------------------------------------------------

beta = 5
T = 2

C = beta * (T*s + 1) / (beta*T*s + 1)

print("\nLAG COMPENSATOR PARAMETERS")
print("-" * 50)

print("Beta =", beta)
print("Time constant T =", T, "seconds")

print("\nLAG COMPENSATOR TRANSFER FUNCTION")
print("-" * 50)
print(C)

# --------------------------------------------------
# 3. POLES AND ZEROS
# --------------------------------------------------

poles_C = ct.poles(C)
zeros_C = ct.zeros(C)

print("\nCOMPENSATOR POLES AND ZEROS")
print("-" * 50)

print("Zeros =", zeros_C)
print("Poles =", poles_C)

print("Zero frequency =", 1/T, "rad/s")
print("Pole frequency =", 1/(beta*T), "rad/s")

# --------------------------------------------------
# 4. COMPENSATED OPEN-LOOP SYSTEM
# --------------------------------------------------

L_uncompensated = G
L_compensated = C * G

print("\nUNCOMPENSATED OPEN-LOOP SYSTEM")
print("-" * 50)
print(L_uncompensated)

print("\nLAG COMPENSATED OPEN-LOOP SYSTEM")
print("-" * 50)
print(L_compensated)

# --------------------------------------------------
# 5. POLE-ZERO PLOT
# --------------------------------------------------

plt.figure(figsize=(9, 5))

ct.pzmap(C, plot=True, grid=True)

plt.title("Lag Compensator Pole-Zero Map")
plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")

plt.tight_layout()

# --------------------------------------------------
# 6. BODE PLOT COMPARISON
# --------------------------------------------------

omega = np.logspace(-2, 2, 1000)

mag1, phase1, omega1 = ct.frequency_response(
    L_uncompensated, omega
)

mag2, phase2, omega2 = ct.frequency_response(
    L_compensated, omega
)

mag1_db = 20 * np.log10(mag1)
mag2_db = 20 * np.log10(mag2)

phase1_deg = np.degrees(phase1)
phase2_deg = np.degrees(phase2)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Magnitude plot

ax1.semilogx(omega1, mag1_db,
             label="Uncompensated")

ax1.semilogx(omega2, mag2_db,
             label="Lag compensated")

ax1.set_title("Bode Magnitude Plot")
ax1.set_ylabel("Magnitude (dB)")
ax1.grid(True, which="both")
ax1.legend()

# Phase plot

ax2.semilogx(omega1, phase1_deg,
             label="Uncompensated")

ax2.semilogx(omega2, phase2_deg,
             label="Lag compensated")

ax2.set_title("Bode Phase Plot")
ax2.set_xlabel("Frequency (rad/s)")
ax2.set_ylabel("Phase (degrees)")
ax2.grid(True, which="both")
ax2.legend()

plt.tight_layout()
plt.show()

print("\n" + "=" * 65)
print("STAGE 3 - EXERCISE 1 COMPLETED")
print("=" * 65)
