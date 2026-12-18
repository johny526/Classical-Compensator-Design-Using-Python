
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# STAGE 2 - EXERCISE 4
# MAXIMUM PHASE LEAD ANALYSIS
# ==========================================

print("=" * 65)
print("STAGE 2 - EXERCISE 4")
print("MAXIMUM PHASE LEAD AND FREQUENCY ANALYSIS")
print("=" * 65)

# Time constant
T = 1.0

# Different alpha values
alpha_values = [0.75, 0.5, 0.3, 0.2]

# Frequency range
omega = np.logspace(-2, 2, 1000)

# Store phase responses
phase_responses = {}

print("\nMAXIMUM PHASE LEAD CALCULATIONS")
print("-" * 65)

for alpha in alpha_values:

    # Maximum phase lead
    phi_max = np.arcsin(
        (1 - alpha) / (1 + alpha)
    )

    phi_max_deg = np.degrees(phi_max)

    # Frequency of maximum phase lead
    omega_m = 1 / (T * np.sqrt(alpha))

    # Compensator zero and pole frequencies
    omega_z = 1 / T
    omega_p = 1 / (alpha * T)

    print(f"\nAlpha = {alpha}")

    print(f"Maximum phase lead = {phi_max_deg:.4f} degrees")

    print(f"Frequency of maximum phase lead = "
          f"{omega_m:.4f} rad/s")

    print(f"Zero frequency = {omega_z:.4f} rad/s")

    print(f"Pole frequency = {omega_p:.4f} rad/s")

    # Phase response
    phase = (
        np.arctan(omega * T)
        - np.arctan(alpha * omega * T)
    )

    phase_deg = np.degrees(phase)

    phase_responses[alpha] = phase_deg


# ==========================================
# PLOT 1: PHASE LEAD VS FREQUENCY
# ==========================================

plt.figure(figsize=(10, 6))

for alpha in alpha_values:

    plt.semilogx(
        omega,
        phase_responses[alpha],
        label=f"Alpha = {alpha}"
    )

    # Mark maximum phase lead
    phi_max = np.arcsin(
        (1 - alpha) / (1 + alpha)
    )

    omega_m = 1 / (T * np.sqrt(alpha))

    plt.plot(
        omega_m,
        np.degrees(phi_max),
        'o'
    )

plt.title("Phase Lead Characteristics of Lead Compensator")

plt.xlabel("Frequency (rad/s)")
plt.ylabel("Phase Lead (degrees)")

plt.grid(True, which="both")

plt.legend()

plt.tight_layout()

plt.show()


# ==========================================
# PLOT 2: EFFECT OF T
# ==========================================

alpha = 0.3

T_values = [0.5, 1.0, 2.0]

plt.figure(figsize=(10, 6))

for T_value in T_values:

    phase = (
        np.arctan(omega * T_value)
        - np.arctan(alpha * omega * T_value)
    )

    phase_deg = np.degrees(phase)

    plt.semilogx(
        omega,
        phase_deg,
        label=f"T = {T_value}"
    )

plt.title("Effect of Time Constant on Phase Lead")

plt.xlabel("Frequency (rad/s)")
plt.ylabel("Phase Lead (degrees)")

plt.grid(True, which="both")

plt.legend()

plt.tight_layout()

plt.show()

print("\n" + "=" * 65)
print("STAGE 2 - EXERCISE 4 COMPLETED")
print("=" * 65)
