
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ==========================================================
# STAGE 2 - EXERCISE 2
# DESIGN OF A LEAD COMPENSATOR
# ==========================================================

print("=" * 65)
print("STAGE 2 - EXERCISE 2")
print("LEAD COMPENSATOR DESIGN")
print("=" * 65)

# ----------------------------------------------------------
# 1. Plant and compensator parameters
# ----------------------------------------------------------

K = 4
z = 1.8
p = 3

print("\nPlant:")
print("G(s) = 1 / [s(s+2)]")

print("\nLead Compensator:")
print(f"Gc(s) = {K}(s+{z}) / (s+{p})")

# ----------------------------------------------------------
# 2. Uncompensated closed-loop system
# ----------------------------------------------------------

num_uncomp = [1]
den_uncomp = [1, 2, 1]

sys_uncomp = signal.TransferFunction(
    num_uncomp, den_uncomp
)

# ----------------------------------------------------------
# 3. Compensated closed-loop system
# ----------------------------------------------------------

num_comp = [K, K*z]
den_comp = [1, p+2, 2*p+K, K*z]

sys_comp = signal.TransferFunction(
    num_comp, den_comp
)

print("\nUncompensated closed-loop system:")
print("T0(s) = 1 / (s^2 + 2s + 1)")

print("\nCompensated closed-loop system:")
print(f"Numerator coefficients: {num_comp}")
print(f"Denominator coefficients: {den_comp}")

# ----------------------------------------------------------
# 4. Calculate closed-loop poles and zeros
# ----------------------------------------------------------

poles_uncomp = np.roots(den_uncomp)
poles_comp = np.roots(den_comp)
zeros_comp = np.roots(num_comp)

print("\nUncompensated poles:")
print(poles_uncomp)

print("\nCompensated poles:")
print(poles_comp)

print("\nCompensated zeros:")
print(zeros_comp)

# ----------------------------------------------------------
# 5. Stability check
# ----------------------------------------------------------

stable_uncomp = np.all(np.real(poles_uncomp) < 0)
stable_comp = np.all(np.real(poles_comp) < 0)

print("\nStability:")
print("Uncompensated:", "Stable" if stable_uncomp else "Unstable")
print("Compensated:", "Stable" if stable_comp else "Unstable")

# ----------------------------------------------------------
# 6. Step response
# ----------------------------------------------------------

t = np.linspace(0, 8, 8001)

t1, y1 = signal.step(sys_uncomp, T=t)
t2, y2 = signal.step(sys_comp, T=t)

# ----------------------------------------------------------
# 7. Calculate transient response parameters
# ----------------------------------------------------------

def response_parameters(t, y):

    final_value = 1.0

    # Rise time: 10% to 90%

    index_10 = np.where(y >= 0.1 * final_value)[0]
    index_90 = np.where(y >= 0.9 * final_value)[0]

    rise_time = (
        t[index_90[0]] - t[index_10[0]]
    )

    # Percentage overshoot

    peak_value = np.max(y)

    overshoot = max(
        0,
        (peak_value - final_value) / final_value * 100
    )

    # Settling time: 2% criterion

    outside = np.where(
        np.abs(y - final_value) > 0.02 * final_value
    )[0]

    if len(outside) == 0:
        settling_time = 0

    elif outside[-1] + 1 < len(t):
        settling_time = t[outside[-1] + 1]

    else:
        settling_time = np.nan

    return rise_time, settling_time, overshoot, peak_value


# Calculate both systems

r1, s1, o1, peak1 = response_parameters(t1, y1)

r2, s2, o2, peak2 = response_parameters(t2, y2)

# ----------------------------------------------------------
# 8. Display numerical results
# ----------------------------------------------------------

print("\n" + "=" * 65)
print("TRANSIENT RESPONSE COMPARISON")
print("=" * 65)

print("\nUNCOMPENSATED SYSTEM")

print(f"Rise time       = {r1:.4f} s")
print(f"Settling time   = {s1:.4f} s")
print(f"Overshoot       = {o1:.4f} %")
print(f"Peak value      = {peak1:.4f}")
print(f"Final value     = {y1[-1]:.4f}")

print("\nLEAD COMPENSATED SYSTEM")

print(f"Rise time       = {r2:.4f} s")
print(f"Settling time   = {s2:.4f} s")
print(f"Overshoot       = {o2:.4f} %")
print(f"Peak value      = {peak2:.4f}")
print(f"Final value     = {y2[-1]:.4f}")

# ----------------------------------------------------------
# 9. Verify design specifications
# ----------------------------------------------------------

print("\n" + "=" * 65)
print("DESIGN SPECIFICATION VERIFICATION")
print("=" * 65)

print("Overshoot < 10%:",
      "PASS" if o2 < 10 else "FAIL")

print("Settling time < 3 s:",
      "PASS" if s2 < 3 else "FAIL")

print("Rise time < 1.5 s:",
      "PASS" if r2 < 1.5 else "FAIL")

print("Steady-state error = 0:",
      "PASS" if abs(y2[-1] - 1) < 0.001 else "FAIL")

print("System stability:",
      "PASS" if stable_comp else "FAIL")

# ----------------------------------------------------------
# 10. Graph 1: Step response comparison
# ----------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.plot(t1, y1, label="Uncompensated system")
plt.plot(t2, y2, label="Lead compensated system")

plt.axhline(1, color="black", linestyle="--",
            label="Reference")

plt.axhline(1.02, color="gray", linestyle=":")
plt.axhline(0.98, color="gray", linestyle=":")

plt.title("Effect of Lead Compensator on Step Response")

plt.xlabel("Time (seconds)")
plt.ylabel("Output")

plt.grid(True)
plt.legend()
plt.tight_layout()

# ----------------------------------------------------------
# 11. Graph 2: Closed-loop pole-zero locations
# ----------------------------------------------------------

plt.figure(figsize=(8, 6))

plt.scatter(
    np.real(poles_uncomp),
    np.imag(poles_uncomp),
    marker="x",
    s=100,
    label="Uncompensated poles"
)

plt.scatter(
    np.real(poles_comp),
    np.imag(poles_comp),
    marker="x",
    s=100,
    label="Compensated poles"
)

plt.scatter(
    np.real(zeros_comp),
    np.imag(zeros_comp),
    marker="o",
    s=100,
    facecolors="none",
    edgecolors="blue",
    label="Compensated zero"
)

plt.axhline(0, color="black")
plt.axvline(0, color="black")

plt.title("Closed-Loop Pole-Zero Locations")

plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")

plt.grid(True)
plt.legend()
plt.tight_layout()

# ----------------------------------------------------------
# 12. Graph 3: Open-loop Bode plot
# ----------------------------------------------------------

num_ol_uncomp = [1]
den_ol_uncomp = [1, 2, 0]

num_ol_comp = [K, K*z]
den_ol_comp = [1, 5, 6, 0]

ol_uncomp = signal.TransferFunction(
    num_ol_uncomp, den_ol_uncomp
)

ol_comp = signal.TransferFunction(
    num_ol_comp, den_ol_comp
)

w = np.logspace(-2, 2, 1000)

w1, mag1, phase1 = signal.bode(
    ol_uncomp, w=w
)

w2, mag2, phase2 = signal.bode(
    ol_comp, w=w
)

fig, ax = plt.subplots(2, 1, figsize=(10, 8))

ax[0].semilogx(w1, mag1, label="Uncompensated")
ax[0].semilogx(w2, mag2, label="Lead compensated")

ax[0].set_title("Open-Loop Bode Plot")
ax[0].set_ylabel("Magnitude (dB)")
ax[0].grid(True, which="both")
ax[0].legend()

ax[1].semilogx(w1, phase1, label="Uncompensated")
ax[1].semilogx(w2, phase2, label="Lead compensated")

ax[1].set_xlabel("Frequency (rad/s)")
ax[1].set_ylabel("Phase (degrees)")
ax[1].grid(True, which="both")
ax[1].legend()

plt.tight_layout()

# ----------------------------------------------------------
# 13. Completion
# ----------------------------------------------------------

print("\n" + "=" * 65)
print("STAGE 2 - EXERCISE 2 COMPLETED")
print("=" * 65)

plt.show()
