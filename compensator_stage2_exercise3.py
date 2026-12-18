
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# =====================================================
# STAGE 2 - EXERCISE 3
# EFFECT OF POLE-ZERO SEPARATION IN LEAD COMPENSATOR
# =====================================================

print("=" * 65)
print("STAGE 2 - EXERCISE 3")
print("EFFECT OF LEAD COMPENSATOR POLE-ZERO SEPARATION")
print("=" * 65)

# Uncompensated plant
# G(s) = 1 / [s(s+2)]

# Fixed compensator zero
zero = -3

# Different alpha values
alpha_values = [0.75, 0.50, 0.30, 0.20]

# Time vector
t = np.linspace(0, 15, 3000)

# Storage
results = []

# Plot 1: Step responses
plt.figure(figsize=(10, 6))

# Uncompensated system
num = [1]
den = [1, 2, 1]

system = signal.TransferFunction(num, den)

t0, y0 = signal.step(system, T=t)

plt.plot(t0, y0, 'k--', linewidth=2,
         label="Uncompensated")

# Plot 2: Closed-loop pole locations
plt.figure(figsize=(9, 6))

for alpha in alpha_values:

    # Lead compensator:
    # Gc(s) = (s+3)/(alpha*s+3)

    # Closed-loop transfer function:
    # T(s) = (s+3) /
    # [alpha*s^3 + (3+2*alpha)*s^2 + 7*s + 3]

    numerator = [1, 3]

    denominator = [
        alpha,
        3 + 2*alpha,
        7,
        3
    ]

    # Closed-loop system
    sys = signal.TransferFunction(
        numerator, denominator
    )

    # Step response
    time, output = signal.step(sys, T=t)

    plt.figure(1)
    plt.plot(time, output,
             label=f"Alpha = {alpha}")

    # Closed-loop poles
    poles = np.roots(denominator)

    plt.figure(2)
    plt.scatter(
        np.real(poles),
        np.imag(poles),
        marker='x',
        s=90,
        label=f"Alpha = {alpha}"
    )

    # Performance calculations
    final_value = output[-1]

    # Rise time (10% to 90%)
    y10 = 0.1 * final_value
    y90 = 0.9 * final_value

    t10 = np.interp(
        y10, output, time
    )

    t90 = np.interp(
        y90, output, time
    )

    rise_time = t90 - t10

    # Settling time (2% criterion)
    tolerance = 0.02 * abs(final_value)

    outside = np.where(
        np.abs(output - final_value) > tolerance
    )[0]

    if len(outside) > 0 and outside[-1] < len(time)-1:
        settling_time = time[outside[-1] + 1]
    else:
        settling_time = np.nan

    # Overshoot
    peak_value = np.max(output)

    overshoot = max(
        0,
        (peak_value - final_value)
        / abs(final_value) * 100
    )

    # Store results
    results.append([
        alpha,
        rise_time,
        settling_time,
        overshoot,
        final_value
    ])

    # Print results
    print("\nAlpha =", alpha)
    print("Zero location =", zero)
    print("Pole location =", -3/alpha)

    print("Closed-loop poles =", poles)

    print(f"Rise time = {rise_time:.4f} s")
    print(f"Settling time = {settling_time:.4f} s")
    print(f"Overshoot = {overshoot:.4f} %")
    print(f"Final value = {final_value:.4f}")

# -----------------------------------------------------
# Step response plot
# -----------------------------------------------------

plt.figure(1)

plt.axhline(
    1,
    color='black',
    linestyle='--',
    label="Reference"
)

plt.title("Effect of Pole-Zero Separation on Step Response")
plt.xlabel("Time (seconds)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()
plt.tight_layout()

# -----------------------------------------------------
# Pole location plot
# -----------------------------------------------------

plt.figure(2)

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.title("Closed-Loop Pole Locations")
plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")
plt.grid(True)
plt.legend()
plt.tight_layout()

# -----------------------------------------------------
# Performance comparison
# -----------------------------------------------------

print("\n" + "=" * 65)
print("PERFORMANCE COMPARISON")
print("=" * 65)

print(
    f"{'Alpha':<10}"
    f"{'Rise Time':<15}"
    f"{'Settling Time':<17}"
    f"{'Overshoot':<15}"
)

for row in results:

    print(
        f"{row[0]:<10.2f}"
        f"{row[1]:<15.4f}"
        f"{row[2]:<17.4f}"
        f"{row[3]:<15.4f}"
    )

print("\nSTAGE 2 - EXERCISE 3 COMPLETED")

plt.show()
