
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# ============================================================
# CLASSICAL COMPENSATOR DESIGN AND ANALYSIS USING PYTHON
# STAGE 1 - EXERCISE 3
# EFFECT OF PROPORTIONAL GAIN ON ORIGINAL PLANT
#
# G(s) = 1/[s(s+2)]
# C(s) = K
# Unity negative feedback
# ============================================================


# ------------------------------------------------------------
# FUNCTION 1: CREATE CLOSED-LOOP SYSTEM
# ------------------------------------------------------------

def create_closed_loop_system(K):

    numerator = [K]

    denominator = [1, 2, K]

    system = signal.TransferFunction(
        numerator,
        denominator
    )

    return system


# ------------------------------------------------------------
# FUNCTION 2: CALCULATE PERFORMANCE PARAMETERS
# ------------------------------------------------------------

def calculate_performance(K, time):

    system = create_closed_loop_system(K)

    t, y = signal.step(system, T=time)

    # Theoretical final value for K > 0
    final_value = 1.0

    # Rise time: 10% to 90%

    def crossing_time(level):

        indices = np.where(y >= level)[0]

        if len(indices) == 0:
            return np.nan

        index = indices[0]

        if index == 0:
            return t[0]

        return np.interp(
            level,
            y[index-1:index+1],
            t[index-1:index+1]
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

    elif outside[-1] < len(t) - 1:

        settling_time = t[outside[-1] + 1]

    else:

        settling_time = np.nan

    # Peak value and percentage overshoot

    peak_value = np.max(y)

    overshoot = max(
        0,
        (peak_value - final_value) * 100
    )

    # Closed-loop poles

    poles = np.roots([1, 2, K])

    # Natural frequency and damping ratio

    wn = np.sqrt(K)

    zeta = 1 / wn

    return {
        "system": system,
        "time": t,
        "response": y,
        "poles": poles,
        "wn": wn,
        "zeta": zeta,
        "rise_time": rise_time,
        "settling_time": settling_time,
        "overshoot": overshoot,
        "final_value": y[-1]
    }


# ============================================================
# EXPERIMENT 1: DIFFERENT PROPORTIONAL GAINS
# ============================================================

K_values = [0.25, 0.5, 1, 2, 4, 9]

time = np.linspace(0, 60, 12001)

results = []

print("\n==============================================")
print("PROPORTIONAL GAIN ANALYSIS")
print("==============================================")

for K in K_values:

    result = calculate_performance(K, time)

    results.append(result)

    print(f"\nProportional gain K = {K}")

    print("Closed-loop poles:", result["poles"])

    print(
        f"Natural frequency = {result['wn']:.4f} rad/s"
    )

    print(
        f"Damping ratio = {result['zeta']:.4f}"
    )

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


# ============================================================
# EXPERIMENT 2: CLOSED-LOOP POLE-ZERO DIAGRAM
# ============================================================

plt.figure(figsize=(10, 7))

for K, result in zip(K_values, results):

    poles = result["poles"]

    plt.scatter(
        np.real(poles),
        np.imag(poles),
        marker='x',
        s=100,
        label=f'K = {K}'
    )

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")

plt.title(
    "Closed-Loop Pole Locations for Different Gains"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ============================================================
# EXPERIMENT 3: STEP RESPONSE COMPARISON
# ============================================================

plt.figure(figsize=(11, 7))

for K, result in zip(K_values, results):

    plt.plot(
        result["time"],
        result["response"],
        linewidth=2,
        label=f'K = {K}'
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
    "Closed-Loop Step Responses for Different Gains"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ============================================================
# EXPERIMENT 4: ROOT LOCUS
# ============================================================

# Open-loop transfer function:
# G0(s) = 1/[s(s+2)]
#
# Characteristic equation:
# 1 + K*G0(s) = 0
#
# s^2 + 2s + K = 0

K_root = np.linspace(0, 10, 1000)

root_branch_1 = []
root_branch_2 = []

for K in K_root:

    poles = np.roots([1, 2, K])

    root_branch_1.append(poles[0])
    root_branch_2.append(poles[1])

root_branch_1 = np.array(root_branch_1)
root_branch_2 = np.array(root_branch_2)

plt.figure(figsize=(10, 7))

plt.plot(
    np.real(root_branch_1),
    np.imag(root_branch_1),
    linewidth=2,
    label='Root locus branch 1'
)

plt.plot(
    np.real(root_branch_2),
    np.imag(root_branch_2),
    linewidth=2,
    label='Root locus branch 2'
)

# Open-loop poles

plt.scatter(
    [0, -2],
    [0, 0],
    marker='x',
    color='red',
    s=120,
    label='Open-loop poles'
)

# Breakaway point

plt.scatter(
    -1,
    0,
    marker='o',
    color='black',
    s=80,
    label='Breakaway point (K=1)'
)

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")

plt.title(
    "Root Locus of G(s) = 1/[s(s+2)]"
)

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# ============================================================
# EXPERIMENT 5: NATURAL FREQUENCY AND DAMPING RATIO
# ============================================================

wn_values = [r["wn"] for r in results]

zeta_values = [r["zeta"] for r in results]

fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.plot(
    K_values,
    wn_values,
    marker='o',
    linewidth=2,
    label='Natural frequency'
)

ax1.set_xlabel("Proportional Gain K")
ax1.set_ylabel("Natural Frequency (rad/s)")

ax1.grid(True)

ax2 = ax1.twinx()

ax2.plot(
    K_values,
    zeta_values,
    marker='s',
    linestyle='--',
    linewidth=2,
    label='Damping ratio'
)

ax2.set_ylabel("Damping Ratio")

plt.title(
    "Effect of Proportional Gain on System Parameters"
)

lines1, labels1 = ax1.get_legend_handles_labels()

lines2, labels2 = ax2.get_legend_handles_labels()

ax1.legend(
    lines1 + lines2,
    labels1 + labels2,
    loc='upper left'
)

plt.tight_layout()
plt.show()


# ============================================================
# PROJECT COMPLETION
# ============================================================

print("\n==============================================")
print("STAGE 1 - EXERCISE 3 COMPLETED")
print("==============================================")
