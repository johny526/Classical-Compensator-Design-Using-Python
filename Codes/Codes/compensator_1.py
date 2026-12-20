
import numpy as np
import matplotlib.pyplot as plt

from scipy import signal
from scipy.optimize import brentq

# ============================================================
# CLASSICAL COMPENSATOR DESIGN AND ANALYSIS USING PYTHON
# STAGE 1 - EXERCISE 1
# UNCOMPENSATED SYSTEM ANALYSIS
# ============================================================

# 1. Define the open-loop transfer function
# G(s) = 1 / [s(s+2)]

num_G = [1]
den_G = [1, 2, 0]

G = signal.TransferFunction(num_G, den_G)

# 2. Define the closed-loop transfer function
# T(s) = G(s) / [1 + G(s)]
#      = 1 / (s^2 + 2s + 1)

num_T = [1]
den_T = [1, 2, 1]

T = signal.TransferFunction(num_T, den_T)

# 3. Calculate open-loop poles and zeros

zeros_G = np.roots(num_G)
poles_G = np.roots(den_G)

print("\nOPEN-LOOP SYSTEM")
print("-----------------------------")
print("Transfer function: G(s) = 1/[s(s+2)]")
print("Open-loop zeros:", zeros_G)
print("Open-loop poles:", poles_G)

# 4. Calculate closed-loop poles and zeros

zeros_T = np.roots(num_T)
poles_T = np.roots(den_T)

print("\nCLOSED-LOOP SYSTEM")
print("-----------------------------")
print("Transfer function: T(s) = 1/(s^2+2s+1)")
print("Closed-loop zeros:", zeros_T)
print("Closed-loop poles:", poles_T)

# 5. Calculate second-order system parameters

wn = 1.0
zeta = 1.0

print("\nSECOND-ORDER PARAMETERS")
print("-----------------------------")
print("Natural frequency =", wn, "rad/s")
print("Damping ratio =", zeta)

# 6. Calculate unit-step response

t = np.linspace(0, 12, 2000)

time, y = signal.step(T, T=t)

final_value = y[-1]

# Calculate rise time (10% to 90%)

def step_response(t):
    return 1 - (1 + t) * np.exp(-t)

t10 = brentq(
    lambda x: step_response(x) - 0.1,
    0, 10
)

t90 = brentq(
    lambda x: step_response(x) - 0.9,
    0, 10
)

rise_time = t90 - t10

# Calculate settling time (2%)

settling_time = brentq(
    lambda x: (1 + x) * np.exp(-x) - 0.02,
    0, 20
)

# Calculate overshoot

peak_value = np.max(y)

overshoot = max(
    0,
    (peak_value - final_value) / final_value * 100
)

# Calculate steady-state error

steady_state_error = abs(1 - final_value)

print("\nSTEP RESPONSE ANALYSIS")
print("-----------------------------")
print(f"Rise time (10-90%) = {rise_time:.4f} s")
print(f"Settling time (2%) = {settling_time:.4f} s")
print(f"Peak value = {peak_value:.4f}")
print(f"Percentage overshoot = {overshoot:.4f} %")
print(f"Final value = {final_value:.4f}")
print(f"Steady-state error = {steady_state_error:.6f}")

# 7. Calculate frequency response

w = np.logspace(-2, 2, 2000)

w, H = signal.freqresp(G, w)

magnitude = np.abs(H)

magnitude_db = 20 * np.log10(magnitude)

phase_deg = np.unwrap(np.angle(H)) * 180 / np.pi

# 8. Calculate gain crossover frequency

def magnitude_equation(w):
    return 1 / (w * np.sqrt(w**2 + 4)) - 1

w_gc = brentq(magnitude_equation, 0.01, 10)

phase_gc = -90 - np.degrees(np.arctan(w_gc / 2))

phase_margin = 180 + phase_gc

# Phase crossover is approached asymptotically.
gain_margin = np.inf

print("\nSTABILITY MARGINS")
print("-----------------------------")
print(f"Gain crossover frequency = {w_gc:.4f} rad/s")
print(f"Phase at gain crossover = {phase_gc:.4f} degrees")
print(f"Phase margin = {phase_margin:.4f} degrees")
print("Gain margin = Infinity")

# 9. Plot pole-zero diagrams

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Open-loop pole-zero plot

ax[0].scatter(
    np.real(poles_G),
    np.imag(poles_G),
    marker='x',
    s=100,
    label='Poles'
)

ax[0].scatter(
    np.real(zeros_G),
    np.imag(zeros_G),
    marker='o',
    s=100,
    facecolors='none',
    label='Zeros'
)

ax[0].set_title("Open-Loop Pole-Zero Plot")
ax[0].set_xlabel("Real Axis")
ax[0].set_ylabel("Imaginary Axis")
ax[0].grid(True)
ax[0].axhline(0, color='black')
ax[0].axvline(0, color='black')
ax[0].legend()

# Closed-loop pole-zero plot

ax[1].scatter(
    np.real(poles_T),
    np.imag(poles_T),
    marker='x',
    s=100,
    label='Poles'
)

ax[1].scatter(
    np.real(zeros_T),
    np.imag(zeros_T),
    marker='o',
    s=100,
    facecolors='none',
    label='Zeros'
)

ax[1].set_title("Closed-Loop Pole-Zero Plot")
ax[1].set_xlabel("Real Axis")
ax[1].set_ylabel("Imaginary Axis")
ax[1].grid(True)
ax[1].axhline(0, color='black')
ax[1].axvline(0, color='black')
ax[1].legend()

plt.tight_layout()
plt.show()

# 10. Plot Bode magnitude and phase responses

fig, ax = plt.subplots(2, 1, figsize=(9, 7))

ax[0].semilogx(w, magnitude_db)
ax[0].set_title("Open-Loop Bode Plot")
ax[0].set_ylabel("Magnitude (dB)")
ax[0].grid(True, which='both')

ax[0].axvline(
    w_gc,
    color='red',
    linestyle='--',
    label='Gain crossover'
)

ax[0].axhline(0, color='black', linestyle=':')
ax[0].legend()

ax[1].semilogx(w, phase_deg)
ax[1].set_xlabel("Frequency (rad/s)")
ax[1].set_ylabel("Phase (degrees)")
ax[1].grid(True, which='both')

ax[1].axvline(
    w_gc,
    color='red',
    linestyle='--',
    label='Gain crossover'
)

ax[1].axhline(-180, color='black', linestyle=':')
ax[1].legend()

plt.tight_layout()
plt.show()

# 11. Plot closed-loop unit-step response

plt.figure(figsize=(9, 5))

plt.plot(time, y, linewidth=2, label='Closed-loop response')

plt.axhline(
    1,
    color='red',
    linestyle='--',
    label='Reference input'
)

plt.axhline(
    0.98,
    color='green',
    linestyle=':',
    label='2% settling boundary'
)

plt.axhline(
    1.02,
    color='green',
    linestyle=':'
)

plt.axvline(
    settling_time,
    color='purple',
    linestyle='--',
    label='Settling time'
)

plt.xlabel("Time (seconds)")
plt.ylabel("Output")
plt.title("Closed-Loop Unit-Step Response")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

print("\nEXERCISE 1 COMPLETED")
