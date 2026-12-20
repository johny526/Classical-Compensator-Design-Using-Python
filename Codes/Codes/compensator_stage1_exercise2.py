
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ============================================================
# CLASSICAL COMPENSATOR DESIGN AND ANALYSIS USING PYTHON
# STAGE 1 - EXERCISE 2
# EFFECT OF POLE LOCATIONS ON TRANSIENT RESPONSE
# ============================================================

# ------------------------------------------------------------
# FUNCTION 1: CREATE SECOND-ORDER TRANSFER FUNCTION
# ------------------------------------------------------------

def create_system(zeta, wn):

    # Standard second-order transfer function:
    # T(s) = wn^2 / (s^2 + 2*zeta*wn*s + wn^2)

    numerator = [wn**2]

    denominator = [
        1,
        2*zeta*wn,
        wn**2
    ]

    system = signal.TransferFunction(
        numerator,
        denominator
    )

    return system


# ------------------------------------------------------------
# FUNCTION 2: CALCULATE PERFORMANCE PARAMETERS
# ------------------------------------------------------------

def calculate_performance(zeta, wn, t):

    system = create_system(zeta, wn)

    time, y = signal.step(system, T=t)

    final_value = 1.0

    # Rise time: 10% to 90%

    def crossing_time(level):

        indices = np.where(y >= level)[0]

        if len(indices) == 0:
            return np.nan

        index = indices[0]

        if index == 0:
            return time[0]

        return np.interp(
            level,
            y[index-1:index+1],
            time[index-1:index+1]
        )

    t10 = crossing_time(0.1)
    t90 = crossing_time(0.9)

    rise_time = t90 - t10

    # Settling time: 2% criterion

    outside = np.where(
        np.abs(y - final_value) > 0.02
    )[0]

    if len(outside) == 0:
        settling_time = 0.0

    elif outside[-1] < len(time) - 1:

        settling_time = time[outside[-1] + 1]

    else:
        settling_time = np.nan

    # Peak overshoot

    peak_value = np.max(y)

    overshoot = max(
        0,
        (peak_value - final_value) * 100
    )

    # Closed-loop poles

    poles = np.roots([
        1,
        2*zeta*wn,
        wn**2
    ])

    return {
        "system": system,
        "time": time,
        "response": y,
        "poles": poles,
        "rise_time": rise_time,
        "settling_time": settling_time,
        "overshoot": overshoot,
        "final_value": y[-1]
    }


# ============================================================
# EXPERIMENT A: EFFECT OF DAMPING RATIO
# ============================================================

print("\n==============================================")
print("EXPERIMENT A: EFFECT OF DAMPING RATIO")
print("==============================================")

wn_A = 1.0

zeta_values = [0.3, 0.5, 0.7, 1.0, 1.5]

t_A = np.linspace(0, 40, 4001)

results_A = []

for zeta in zeta_values:

    result = calculate_performance(
        zeta,
        wn_A,
        t_A
    )

    results_A.append(result)

    print(f"\nDamping ratio = {zeta}")

    print("Closed-loop poles:", result["poles"])

    print(
        f"Rise time = {result['rise_time']:.4f} s"
    )

    print(
        f"Settling time = {result['settling_time']:.4f} s"
    )

    print(
        f"Overshoot = {result['overshoot']:.4f} %"
    )

    print(
        f"Final value = {result['final_value']:.4f}"
    )


# ------------------------------------------------------------
# PLOT A1: POLE-ZERO DIAGRAMS
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

for zeta, result in zip(zeta_values, results_A):

    poles = result["poles"]

    plt.scatter(
        np.real(poles),
        np.imag(poles),
        s=80,
        marker='x',
        label=f'Zeta = {zeta}'
    )

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")

plt.title(
    "Closed-Loop Pole Locations for Different Damping Ratios"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# PLOT A2: STEP RESPONSES
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

for zeta, result in zip(zeta_values, results_A):

    plt.plot(
        result["time"],
        result["response"],
        linewidth=2,
        label=f'Zeta = {zeta}'
    )

plt.axhline(
    1,
    color='black',
    linestyle='--',
    label='Reference'
)

plt.xlabel("Time (seconds)")
plt.ylabel("Output")

plt.title(
    "Effect of Damping Ratio on Step Response"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ============================================================
# EXPERIMENT B: EFFECT OF NATURAL FREQUENCY
# ============================================================

print("\n==============================================")
print("EXPERIMENT B: EFFECT OF NATURAL FREQUENCY")
print("==============================================")

zeta_B = 0.7

wn_values = [0.5, 1.0, 2.0]

t_B = np.linspace(0, 40, 4001)

results_B = []

for wn in wn_values:

    result = calculate_performance(
        zeta_B,
        wn,
        t_B
    )

    results_B.append(result)

    print(f"\nNatural frequency = {wn} rad/s")

    print("Closed-loop poles:", result["poles"])

    print(
        f"Rise time = {result['rise_time']:.4f} s"
    )

    print(
        f"Settling time = {result['settling_time']:.4f} s"
    )

    print(
        f"Overshoot = {result['overshoot']:.4f} %"
    )

    print(
        f"Final value = {result['final_value']:.4f}"
    )


# ------------------------------------------------------------
# PLOT B1: POLE-ZERO DIAGRAMS
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

for wn, result in zip(wn_values, results_B):

    poles = result["poles"]

    plt.scatter(
        np.real(poles),
        np.imag(poles),
        s=80,
        marker='x',
        label=f'Wn = {wn}'
    )

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")

plt.title(
    "Closed-Loop Pole Locations for Different Natural Frequencies"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ------------------------------------------------------------
# PLOT B2: STEP RESPONSES
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

for wn, result in zip(wn_values, results_B):

    plt.plot(
        result["time"],
        result["response"],
        linewidth=2,
        label=f'Wn = {wn} rad/s'
    )

plt.axhline(
    1,
    color='black',
    linestyle='--',
    label='Reference'
)

plt.xlabel("Time (seconds)")
plt.ylabel("Output")

plt.title(
    "Effect of Natural Frequency on Step Response"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


print("\n==============================================")
print("STAGE 1 - EXERCISE 2 COMPLETED")
print("==============================================")
