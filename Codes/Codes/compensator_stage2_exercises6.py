
import numpy as np
import matplotlib.pyplot as plt
import control as ct

print("=" * 65)
print("STAGE 2 - EXERCISE 6")
print("LEAD COMPENSATOR DESIGN FOR A SPECIFIED PHASE MARGIN")
print("=" * 65)

# --------------------------------------------------
# 1. PLANT TRANSFER FUNCTION
# --------------------------------------------------

s = ct.tf('s')

G = 1 / (s * (s + 2))

print("\nPLANT TRANSFER FUNCTION")
print("-" * 55)
print(G)

# --------------------------------------------------
# 2. DESIGN SPECIFICATIONS
# --------------------------------------------------

PM_required = 90.0
safety_allowance = 5.0
wc = 1.0

# Phase of plant at desired crossover frequency

plant_phase = -90 - np.degrees(np.arctan(wc / 2))

PM_uncompensated_at_wc = 180 + plant_phase

# Required phase lead

phi = (PM_required -
       PM_uncompensated_at_wc +
       safety_allowance)

print("\nDESIGN SPECIFICATIONS")
print("-" * 55)

print(f"Required phase margin = {PM_required:.4f} degrees")
print(f"Design frequency = {wc:.4f} rad/s")
print(f"Plant phase = {plant_phase:.4f} degrees")
print(f"Uncompensated PM at design frequency = "
      f"{PM_uncompensated_at_wc:.4f} degrees")
print(f"Safety allowance = {safety_allowance:.4f} degrees")
print(f"Required phase lead = {phi:.4f} degrees")

# --------------------------------------------------
# 3. CALCULATE ALPHA AND TIME CONSTANT
# --------------------------------------------------

alpha = ((1 - np.sin(np.radians(phi))) /
         (1 + np.sin(np.radians(phi))))

T = 1 / (wc * np.sqrt(alpha))

zero_frequency = 1 / T
pole_frequency = 1 / (alpha * T)

print("\nCOMPENSATOR PARAMETERS")
print("-" * 55)

print(f"Alpha = {alpha:.4f}")
print(f"Time constant T = {T:.4f} seconds")
print(f"Zero frequency = {zero_frequency:.4f} rad/s")
print(f"Pole frequency = {pole_frequency:.4f} rad/s")

# --------------------------------------------------
# 4. CONSTRUCT LEAD COMPENSATOR
# --------------------------------------------------

Gc = (T * s + 1) / (alpha * T * s + 1)

# Calculate gain to obtain crossover at wc

L_without_gain = Gc * G

K = 1 / abs(ct.evalfr(L_without_gain, 1j * wc))

Gc_total = K * Gc

L_compensated = Gc_total * G

print("\nLEAD COMPENSATOR TRANSFER FUNCTION")
print("-" * 55)
print(Gc_total)

print(f"\nCompensator gain K = {K:.4f}")

# --------------------------------------------------
# 5. OPEN-LOOP SYSTEMS
# --------------------------------------------------

L_uncompensated = G

# --------------------------------------------------
# 6. CLOSED-LOOP SYSTEMS
# --------------------------------------------------

T_uncompensated = ct.feedback(L_uncompensated, 1)

T_compensated = ct.feedback(L_compensated, 1)

print("\nCLOSED-LOOP TRANSFER FUNCTIONS")
print("-" * 55)

print("\nUncompensated:")
print(T_uncompensated)

print("\nLead compensated:")
print(T_compensated)

# --------------------------------------------------
# 7. STABILITY MARGIN COMPARISON
# --------------------------------------------------

gm1, pm1, wcg1, wcp1 = ct.margin(L_uncompensated)

gm2, pm2, wcg2, wcp2 = ct.margin(L_compensated)

print("\nSTABILITY MARGIN COMPARISON")
print("-" * 55)

print("\nUncompensated system")

print(f"Gain margin = {gm1:.4f}")
print(f"Phase margin = {pm1:.4f} degrees")
print(f"Gain crossover frequency = {wcp1:.4f} rad/s")

print("\nLead compensated system")

print(f"Gain margin = {gm2:.4f}")
print(f"Phase margin = {pm2:.4f} degrees")
print(f"Gain crossover frequency = {wcp2:.4f} rad/s")

# --------------------------------------------------
# 8. STEP RESPONSE ANALYSIS
# --------------------------------------------------

t = np.linspace(0, 15, 1500)

t1, y1 = ct.step_response(T_uncompensated, T=t)

t2, y2 = ct.step_response(T_compensated, T=t)

info1 = ct.step_info(T_uncompensated, T=t)
info2 = ct.step_info(T_compensated, T=t)

print("\nSTEP RESPONSE PERFORMANCE")
print("-" * 55)

for name, info in [
    ("Uncompensated", info1),
    ("Lead compensated", info2)
]:

    print(f"\n{name}")
    print(f"Rise time = {info['RiseTime']:.4f} s")
    print(f"Settling time = {info['SettlingTime']:.4f} s")
    print(f"Overshoot = {info['Overshoot']:.4f} %")
    print(f"Peak time = {info['PeakTime']:.4f} s")

# --------------------------------------------------
# 9. BODE PLOT COMPARISON
# --------------------------------------------------

omega = np.logspace(-2, 2, 1000)

mag1, phase1, omega = ct.frequency_response(
    L_uncompensated, omega
)

mag2, phase2, omega = ct.frequency_response(
    L_compensated, omega
)

mag1_db = 20 * np.log10(np.squeeze(mag1))
mag2_db = 20 * np.log10(np.squeeze(mag2))

phase1_deg = np.degrees(np.squeeze(phase1))
phase2_deg = np.degrees(np.squeeze(phase2))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

ax1.semilogx(omega, mag1_db, label="Uncompensated")
ax1.semilogx(omega, mag2_db, label="Lead compensated")

ax1.axvline(wc, linestyle="--", label="Designed frequency")

ax1.set_title("Bode Magnitude Plot")
ax1.set_ylabel("Magnitude (dB)")
ax1.grid(True, which="both")
ax1.legend()

ax2.semilogx(omega, phase1_deg, label="Uncompensated")
ax2.semilogx(omega, phase2_deg, label="Lead compensated")

ax2.axvline(wc, linestyle="--", label="Designed frequency")

ax2.set_title("Bode Phase Plot")
ax2.set_xlabel("Frequency (rad/s)")
ax2.set_ylabel("Phase (degrees)")
ax2.grid(True, which="both")
ax2.legend()

plt.tight_layout()
plt.show()

# --------------------------------------------------
# 10. STEP RESPONSE COMPARISON
# --------------------------------------------------

plt.figure(figsize=(10, 6))

plt.plot(t1, y1, label="Uncompensated")
plt.plot(t2, y2, label="Lead compensated")

plt.axhline(1, color="black", linestyle="--",
            label="Reference")

plt.title("Step Response Comparison")
plt.xlabel("Time (seconds)")
plt.ylabel("Output")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# --------------------------------------------------
# 11. COMPLETION
# --------------------------------------------------

print("\n" + "=" * 65)
print("STAGE 2 - EXERCISE 6 COMPLETED")
print("=" * 65)
