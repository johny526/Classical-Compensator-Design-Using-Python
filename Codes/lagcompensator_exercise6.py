
import numpy as np
import matplotlib.pyplot as plt
import control as ct

# ==========================================
# 1. Define plant
# ==========================================

s = ct.tf('s')

G = 1 / (s * (s + 1) * (s + 2))

T_uncomp = ct.feedback(G, 1)

# ==========================================
# 2. Design specifications
# ==========================================

z = 0.02

beta_values = [2, 5, 10, 20]

compensators = {}
open_loop = {}
closed_loop = {}

# ==========================================
# 3. Calculate compensators
# ==========================================

print("\nLAG COMPENSATOR DESIGNS")

for beta in beta_values:

    p = z / beta

    Gc = (s + z) / (s + p)

    G_open = Gc * G

    G_closed = ct.feedback(G_open, 1)

    compensators[beta] = Gc
    open_loop[beta] = G_open
    closed_loop[beta] = G_closed

    print("\nBeta =", beta)
    print("Zero =", -z)
    print("Pole =", -p)
    print("Compensator:")
    print(Gc)

# ==========================================
# 4. Steady-state error analysis
# ==========================================

Kv_uncomp = 0.5

print("\nSTEADY-STATE ERROR COMPARISON")

print("Uncompensated Kv =", Kv_uncomp)
print("Uncompensated ramp error =", 1/Kv_uncomp)

for beta in beta_values:

    Kv = beta * Kv_uncomp
    ess = 1 / Kv

    print("\nBeta =", beta)
    print("Velocity error constant =", Kv)
    print("Ramp steady-state error =", ess)

# ==========================================
# 5. Pole-zero locations
# ==========================================

plt.figure(figsize=(10, 6))

for beta in beta_values:

    poles = ct.poles(open_loop[beta])
    zeros = ct.zeros(open_loop[beta])

    plt.scatter(np.real(poles), np.imag(poles),
                marker='x', label=f'Poles beta={beta}')

    plt.scatter(np.real(zeros), np.imag(zeros),
                marker='o', facecolors='none')

plt.axhline(0, color='black', linewidth=0.7)
plt.axvline(0, color='black', linewidth=0.7)

plt.title("Open-Loop Pole-Zero Locations")
plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")
plt.grid(True)
plt.legend()
plt.show()

# ==========================================
# 6. Bode plot comparison
# ==========================================

omega = np.logspace(-4, 1, 1000)

plt.figure(figsize=(10, 7))

for beta in beta_values:

    response = ct.frequency_response(
        open_loop[beta], omega
    )

    magnitude = np.squeeze(response.magnitude)
    phase = np.squeeze(response.phase)

    plt.subplot(2, 1, 1)

    plt.semilogx(
        omega,
        20*np.log10(magnitude),
        label=f'Beta={beta}'
    )

    plt.subplot(2, 1, 2)

    plt.semilogx(
        omega,
        np.rad2deg(phase),
        label=f'Beta={beta}'
    )

plt.subplot(2, 1, 1)
plt.title("Bode Magnitude Comparison")
plt.ylabel("Magnitude (dB)")
plt.grid(True)
plt.legend()

plt.subplot(2, 1, 2)
plt.title("Bode Phase Comparison")
plt.xlabel("Frequency (rad/s)")
plt.ylabel("Phase (degrees)")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()

# ==========================================
# 7. Closed-loop step response
# ==========================================

t = np.linspace(0, 160, 4000)

plt.figure(figsize=(10, 6))

t1, y1 = ct.step_response(T_uncomp, T=t)

plt.plot(t1, y1, label="Uncompensated",
         linewidth=2)

for beta in beta_values:

    t2, y2 = ct.step_response(
        closed_loop[beta], T=t
    )

    plt.plot(t2, y2, label=f'Beta={beta}')

plt.title("Step Response for Different Beta Values")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.legend()
plt.show()

# ==========================================
# 8. Transient performance comparison
# ==========================================

print("\nSTEP RESPONSE PERFORMANCE")

systems = {"Uncompensated": T_uncomp}

for beta in beta_values:
    systems[f"Beta={beta}"] = closed_loop[beta]

for name, system in systems.items():

    info = ct.step_info(system)

    print("\n", name)

    print("Rise Time =", info['RiseTime'])
    print("Settling Time =", info['SettlingTime'])
    print("Overshoot =", info['Overshoot'])
    print("Peak Time =", info['PeakTime'])

# ==========================================
# 9. Stability margins
# ==========================================

print("\nSTABILITY MARGIN COMPARISON")

gm, pm, sm, wpc, wgc, wms = ct.stability_margins(G)

print("\nUncompensated System")
print("Gain Margin =", gm)
print("Phase Margin =", pm)
print("Gain Crossover =", wgc)

for beta in beta_values:

    gm, pm, sm, wpc, wgc, wms = (
        ct.stability_margins(open_loop[beta])
    )

    print("\nBeta =", beta)
    print("Gain Margin =", gm)
    print("Phase Margin =", pm)
    print("Gain Crossover =", wgc)

print("\nPROGRAM EXECUTION COMPLETED")
