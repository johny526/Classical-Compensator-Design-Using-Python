
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ============================================
# STAGE 2 - EXERCISE 1
# LEAD COMPENSATOR DESIGN
# ============================================

# Original plant:
# G(s) = 1 / [s(s+2)]

# Lead compensator:
# Gc(s) = (s+1)/(s+5)

# --------------------------------------------
# 1. Uncompensated closed-loop system
# --------------------------------------------

num_uncomp = [1]
den_uncomp = [1, 2, 1]

sys_uncomp = signal.TransferFunction(
    num_uncomp, den_uncomp
)

# --------------------------------------------
# 2. Compensated closed-loop system
# --------------------------------------------

num_comp = [1, 1]
den_comp = [1, 7, 11, 1]

sys_comp = signal.TransferFunction(
    num_comp, den_comp
)

# --------------------------------------------
# 3. Open-loop poles and zeros
# --------------------------------------------

open_loop_poles = [0, -2, -5]
open_loop_zeros = [-1]

# Closed-loop poles
poles_uncomp = np.roots(den_uncomp)
poles_comp = np.roots(den_comp)

# --------------------------------------------
# 4. Time response
# --------------------------------------------

t = np.linspace(0, 25, 5000)

t1, y1 = signal.step(sys_uncomp, T=t)
t2, y2 = signal.step(sys_comp, T=t)

# --------------------------------------------
# 5. Performance parameters
# --------------------------------------------

def calculate_parameters(t, y):

    final_value = y[-1]

    # Rise time: 10% to 90%
    y10 = 0.1 * final_value
    y90 = 0.9 * final_value

    t10 = np.interp(y10, y, t)
    t90 = np.interp(y90, y, t)

    rise_time = t90 - t10

    # Settling time: 2% criterion
    tolerance = 0.02 * abs(final_value)

    outside = np.where(
        np.abs(y - final_value) > tolerance
    )[0]

    if len(outside) == 0:
        settling_time = 0
    elif outside[-1] < len(t) - 1:
        settling_time = t[outside[-1] + 1]
    else:
        settling_time = np.nan

    # Percentage overshoot
    peak_value = np.max(y)

    overshoot = max(
        0,
        (peak_value - final_value)
        / abs(final_value) * 100
    )

    return (
        rise_time,
        settling_time,
        overshoot,
        final_value,
        peak_value
    )


# --------------------------------------------
# 6. Display numerical results
# --------------------------------------------

print("=" * 55)
print("STAGE 2 - EXERCISE 1")
print("LEAD COMPENSATOR ANALYSIS")
print("=" * 55)

systems = [
    ("Uncompensated", poles_uncomp, t1, y1),
    ("Lead Compensated", poles_comp, t2, y2)
]

for name, poles, time, response in systems:

    rise, settling, os, final, peak = (
        calculate_parameters(time, response)
    )

    print("\nSystem:", name)

    print("Closed-loop poles:", poles)

    print(f"Rise time       = {rise:.4f} s")
    print(f"Settling time   = {settling:.4f} s")
    print(f"Overshoot       = {os:.4f} %")
    print(f"Peak value      = {peak:.4f}")
    print(f"Final value     = {final:.4f}")


# --------------------------------------------
# 7. Plot open-loop pole-zero locations
# --------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    np.real(open_loop_poles),
    np.imag(open_loop_poles),
    marker='x',
    s=120,
    color='red',
    label='Open-loop poles'
)

plt.scatter(
    np.real(open_loop_zeros),
    np.imag(open_loop_zeros),
    marker='o',
    s=120,
    facecolors='none',
    edgecolors='blue',
    label='Open-loop zero'
)

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.title("Open-Loop Pole-Zero Locations")
plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")
plt.grid(True)
plt.legend()
plt.show()


# --------------------------------------------
# 8. Plot closed-loop pole locations
# --------------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    np.real(poles_uncomp),
    np.imag(poles_uncomp),
    marker='x',
    s=120,
    label='Uncompensated poles'
)

plt.scatter(
    np.real(poles_comp),
    np.imag(poles_comp),
    marker='o',
    s=100,
    facecolors='none',
    label='Compensated poles'
)

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.title("Closed-Loop Pole Locations")
plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")
plt.grid(True)
plt.legend()
plt.show()


# --------------------------------------------
# 9. Compare step responses
# --------------------------------------------

plt.figure(figsize=(10, 6))

plt.plot(
    t1, y1,
    label='Uncompensated system',
    linewidth=2
)

plt.plot(
    t2, y2,
    label='Lead compensated system',
    linewidth=2
)

plt.axhline(
    1,
    color='black',
    linestyle='--',
    label='Reference'
)

plt.title("Effect of Lead Compensator on Step Response")
plt.xlabel("Time (seconds)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()
plt.show()


print("\n" + "=" * 55)
print("STAGE 2 - EXERCISE 1 COMPLETED")
print("=" * 55)
