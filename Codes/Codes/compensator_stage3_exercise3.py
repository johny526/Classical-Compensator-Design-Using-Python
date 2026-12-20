
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# -----------------------------------------
# STAGE 3 - EXERCISE 3
# CLOSED-LOOP PERFORMANCE OF LAG COMPENSATOR
# -----------------------------------------

s = ct.TransferFunction.s

# Plant transfer function
G = 1 / ((s + 1) * (s + 2))

# Fixed time constant
T = 2

# Beta values
beta_values = [2, 5, 10]

# Simulation time
t = np.linspace(0, 30, 3000)

# Uncompensated closed-loop system
T_uncomp = ct.feedback(G, 1)

# Store systems
systems = [("Uncompensated", T_uncomp)]

print("\nSTAGE 3 - EXERCISE 3")
print("CLOSED-LOOP PERFORMANCE ANALYSIS")
print("=" * 55)

print("\nPLANT TRANSFER FUNCTION")
print(G)

print("\nUNCOMPENSATED CLOSED-LOOP SYSTEM")
print(T_uncomp)

# -----------------------------------------
# Construct compensated systems
# -----------------------------------------

for beta in beta_values:

    C = beta * (T * s + 1) / (beta * T * s + 1)

    Tcl = ct.feedback(C * G, 1)

    systems.append((f"Beta = {beta}", Tcl))

# -----------------------------------------
# Step response comparison
# -----------------------------------------

plt.figure(figsize=(10, 6))

for name, system in systems:

    time, response = ct.step_response(system, T=t)

    plt.plot(time, response, label=name)

plt.title("Closed-loop Step Response of Lag Compensator")
plt.xlabel("Time (seconds)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# -----------------------------------------
# Performance parameters
# -----------------------------------------

print("\nPERFORMANCE COMPARISON")
print("=" * 75)

print(
    f"{'System':<18}"
    f"{'Rise Time':>12}"
    f"{'Settling Time':>16}"
    f"{'Overshoot (%)':>16}"
    f"{'Steady Error':>14}"
)

print("-" * 75)

for name, system in systems:

    info = ct.step_info(system, T=t)

    final_value = ct.dcgain(system)

    steady_error = 1 - final_value

    print(
        f"{name:<18}"
        f"{info['RiseTime']:>12.4f}"
        f"{info['SettlingTime']:>16.4f}"
        f"{info['Overshoot']:>16.4f}"
        f"{steady_error:>14.4f}"
    )

# -----------------------------------------
# Theoretical steady-state error
# -----------------------------------------

print("\nTHEORETICAL STEADY-STATE ERROR")
print("-" * 40)

print("Uncompensated:", 2 / 3)

for beta in beta_values:

    error = 2 / (beta + 2)

    print(f"Beta = {beta}: {error:.4f}")

print("\nSTAGE 3 - EXERCISE 3 COMPLETED")
