
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# =====================================================
# STAGE 2 - EXERCISE 5
# DESIGN OF LEAD COMPENSATOR FOR SPECIFIED PHASE LEAD
# =====================================================

print("=" * 65)
print("STAGE 2 - EXERCISE 5")
print("DESIGN OF LEAD COMPENSATOR")
print("=" * 65)

# -----------------------------------------------------
# 1. DESIGN SPECIFICATIONS
# -----------------------------------------------------

phi_max = 30                 # Required phase lead in degrees
wm = 2.0                     # Frequency of maximum phase lead

# -----------------------------------------------------
# 2. CALCULATE ALPHA AND T
# -----------------------------------------------------

sin_phi = np.sin(np.deg2rad(phi_max))

alpha = (1 - sin_phi) / (1 + sin_phi)

T = 1 / (wm * np.sqrt(alpha))

# -----------------------------------------------------
# 3. CALCULATE ZERO AND POLE FREQUENCIES
# -----------------------------------------------------

zero_freq = 1 / T
pole_freq = 1 / (alpha * T)

print("\nDESIGN PARAMETERS")
print("-" * 50)

print(f"Required phase lead = {phi_max:.4f} degrees")
print(f"Frequency of maximum phase lead = {wm:.4f} rad/s")
print(f"Alpha = {alpha:.4f}")
print(f"Time constant T = {T:.4f} seconds")
print(f"Zero frequency = {zero_freq:.4f} rad/s")
print(f"Pole frequency = {pole_freq:.4f} rad/s")

# -----------------------------------------------------
# 4. DEFINE PLANT AND COMPENSATOR
# -----------------------------------------------------

s = ct.tf('s')

G = 1 / (s * (s + 2))

Gc = (1 + T*s) / (1 + alpha*T*s)

# Uncompensated open-loop system
L_uncomp = G

# Compensated open-loop system
L_comp = Gc * G

# Closed-loop systems with unity feedback
T_uncomp = ct.feedback(L_uncomp, 1)

T_comp = ct.feedback(L_comp, 1)

print("\nLEAD COMPENSATOR TRANSFER FUNCTION")
print("-" * 50)

print(Gc)

print("\nPLANT TRANSFER FUNCTION")
print("-" * 50)

print(G)

# -----------------------------------------------------
# 5. VERIFY MAXIMUM PHASE LEAD
# -----------------------------------------------------

phase = np.rad2deg(
    np.arcsin((1 - alpha) / (1 + alpha))
)

wm_calculated = 1 / (T * np.sqrt(alpha))

print("\nDESIGN VERIFICATION")
print("-" * 50)

print(f"Calculated maximum phase lead = {phase:.4f} degrees")
print(f"Calculated maximum phase frequency = "
      f"{wm_calculated:.4f} rad/s")

# -----------------------------------------------------
# 6. FREQUENCY RESPONSE
# -----------------------------------------------------

omega = np.logspace(-2, 2, 1000)

def get_bode_data(system, frequencies):

    response = ct.frequency_response(system, frequencies)

    magnitude = np.asarray(response.magnitude).squeeze()
    phase_angle = np.asarray(response.phase).squeeze()

    magnitude_db = 20 * np.log10(magnitude)
    phase_deg = np.rad2deg(phase_angle)

    return magnitude_db, phase_deg


mag_uncomp, phase_uncomp = get_bode_data(
    L_uncomp, omega
)

mag_comp, phase_comp = get_bode_data(
    L_comp, omega
)

# -----------------------------------------------------
# 7. PLOT BODE DIAGRAM
# -----------------------------------------------------

fig, ax = plt.subplots(2, 1, figsize=(10, 8))

ax[0].semilogx(
    omega, mag_uncomp, label="Uncompensated"
)

ax[0].semilogx(
    omega, mag_comp, label="Lead compensated"
)

ax[0].set_title("Bode Magnitude Plot")
ax[0].set_ylabel("Magnitude (dB)")
ax[0].grid(True, which='both')
ax[0].legend()

ax[1].semilogx(
    omega, phase_uncomp, label="Uncompensated"
)

ax[1].semilogx(
    omega, phase_comp, label="Lead compensated"
)

ax[1].axvline(
    wm, linestyle='--', label="Designed frequency"
)

ax[1].set_title("Bode Phase Plot")
ax[1].set_xlabel("Frequency (rad/s)")
ax[1].set_ylabel("Phase (degrees)")
ax[1].grid(True, which='both')
ax[1].legend()

plt.tight_layout()
plt.show()

# -----------------------------------------------------
# 8. STEP RESPONSE COMPARISON
# -----------------------------------------------------

time = np.linspace(0, 15, 1500)

t1, y1 = ct.step_response(T_uncomp, time)
t2, y2 = ct.step_response(T_comp, time)

plt.figure(figsize=(10, 6))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Lead compensated")

plt.axhline(1, color='black', linestyle='--',
            label="Reference")

plt.title("Step Response Comparison")
plt.xlabel("Time (seconds)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# -----------------------------------------------------
# 9. STABILITY MARGINS
# -----------------------------------------------------

print("\nSTABILITY MARGIN COMPARISON")
print("-" * 50)

for name, system in [
    ("Uncompensated", L_uncomp),
    ("Lead compensated", L_comp)
]:

    gm, pm, wcg, wcp = ct.margin(system)

    print(f"\n{name}")
    print(f"Gain margin = {gm:.4f}")
    print(f"Phase margin = {pm:.4f} degrees")
    print(f"Gain crossover frequency = {wcp:.4f} rad/s")
    print(f"Phase crossover frequency = {wcg:.4f} rad/s")

print("\nSTAGE 2 - EXERCISE 5 COMPLETED")
print("=" * 65)
