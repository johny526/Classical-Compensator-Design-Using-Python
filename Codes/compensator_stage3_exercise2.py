
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# ==========================================
# STAGE 3 - EXERCISE 2
# EFFECT OF BETA AND T ON LAG COMPENSATOR
# ==========================================

s = ct.TransferFunction.s

# Lag compensator
def lag_compensator(beta, T):
    return beta * (T*s + 1) / (beta*T*s + 1)


# Frequency range
omega = np.logspace(-3, 2, 1000)


# Function to plot Bode diagrams
def plot_comparison(systems, title):

    fig, axes = plt.subplots(2, 1, figsize=(10, 8),
                             sharex=True)

    for label, system in systems:

        response = ct.frequency_response(system, omega)

        magnitude = np.asarray(response.magnitude).squeeze()
        phase = np.asarray(response.phase).squeeze()

        magnitude_db = 20 * np.log10(magnitude)
        phase_deg = np.rad2deg(phase)

        axes[0].semilogx(
            omega, magnitude_db, label=label
        )

        axes[1].semilogx(
            omega, phase_deg, label=label
        )

    axes[0].set_title(title)
    axes[0].set_ylabel("Magnitude (dB)")
    axes[0].grid(True, which="both")
    axes[0].legend()

    axes[1].set_xlabel("Frequency (rad/s)")
    axes[1].set_ylabel("Phase (degrees)")
    axes[1].grid(True, which="both")
    axes[1].legend()

    plt.tight_layout()
    plt.show()


# ==========================================
# PART A: EFFECT OF BETA
# T IS CONSTANT
# ==========================================

T = 2

beta_values = [2, 5, 10]

systems_beta = []

print("\nEFFECT OF BETA")
print("-----------------------------")

for beta in beta_values:

    C = lag_compensator(beta, T)

    print(f"\nBeta = {beta}, T = {T}")
    print("Compensator:", C)

    pz = ct.pole_zero_map(C)

    print("Zero:", pz.zeros)
    print("Pole:", pz.poles)

    systems_beta.append(
        (f"Beta = {beta}", C)
    )

plot_comparison(
    systems_beta,
    "Effect of Beta on Lag Compensator"
)


# ==========================================
# PART B: EFFECT OF TIME CONSTANT T
# BETA IS CONSTANT
# ==========================================

beta = 5

T_values = [0.5, 2, 5]

systems_T = []

print("\nEFFECT OF TIME CONSTANT T")
print("-----------------------------")

for T in T_values:

    C = lag_compensator(beta, T)

    print(f"\nBeta = {beta}, T = {T}")
    print("Compensator:", C)

    pz = ct.pole_zero_map(C)

    print("Zero:", pz.zeros)
    print("Pole:", pz.poles)

    systems_T.append(
        (f"T = {T}", C)
    )

plot_comparison(
    systems_T,
    "Effect of Time Constant T on Lag Compensator"
)


print("\nSTAGE 3 - EXERCISE 2 COMPLETED")
