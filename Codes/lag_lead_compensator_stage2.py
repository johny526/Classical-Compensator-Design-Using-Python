import numpy as np
import matplotlib.pyplot as plt
import control as ct

# Define the Laplace variable
s = ct.TransferFunction.s

# Plant transfer function
Gp = 1 / (s * (s + 1) * (s + 2))

# Lead compensator
Gc_lead = (s + 1) / (s + 4)

# Lag compensator
Gc_lag = (s + 0.2) / (s + 0.05)

# Lag-Lead compensator
K = 2
Gc = K * Gc_lead * Gc_lag

# Compensated open-loop system
Gol = Gc * Gp

# Frequency range
omega = np.logspace(-2, 2, 1000)

# Frequency response
mag_lead, phase_lead, w = ct.frequency_response(Gc_lead, omega)
mag_lag, phase_lag, w = ct.frequency_response(Gc_lag, omega)
mag_c, phase_c, w = ct.frequency_response(Gc, omega)
mag_p, phase_p, w = ct.frequency_response(Gp, omega)
mag_ol, phase_ol, w = ct.frequency_response(Gol, omega)

# Convert magnitude to dB
mag_lead_db = 20 * np.log10(mag_lead)
mag_lag_db = 20 * np.log10(mag_lag)
mag_c_db = 20 * np.log10(mag_c)
mag_p_db = 20 * np.log10(mag_p)
mag_ol_db = 20 * np.log10(mag_ol)

# Convert phase to degrees
phase_lead_deg = np.unwrap(phase_lead) * 180 / np.pi
phase_lag_deg = np.unwrap(phase_lag) * 180 / np.pi
phase_c_deg = np.unwrap(phase_c) * 180 / np.pi
phase_p_deg = np.unwrap(phase_p) * 180 / np.pi
phase_ol_deg = np.unwrap(phase_ol) * 180 / np.pi

# Create Bode plots
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Magnitude plot
ax1.semilogx(w, mag_lead_db, label="Lead Compensator")
ax1.semilogx(w, mag_lag_db, label="Lag Compensator")
ax1.semilogx(w, mag_c_db, label="Lag-Lead Compensator")
ax1.semilogx(w, mag_p_db, label="Uncompensated Plant")
ax1.semilogx(w, mag_ol_db, label="Compensated Open-Loop System")

ax1.set_ylabel("Magnitude (dB)")
ax1.set_title("Bode Plot of Lag-Lead Compensator System")
ax1.grid(True, which="both")
ax1.legend()

# Phase plot
ax2.semilogx(w, phase_lead_deg, label="Lead Compensator")
ax2.semilogx(w, phase_lag_deg, label="Lag Compensator")
ax2.semilogx(w, phase_c_deg, label="Lag-Lead Compensator")
ax2.semilogx(w, phase_p_deg, label="Uncompensated Plant")
ax2.semilogx(w, phase_ol_deg, label="Compensated Open-Loop System")

ax2.set_xlabel("Frequency (rad/s)")
ax2.set_ylabel("Phase (degrees)")
ax2.grid(True, which="both")
ax2.legend()

plt.tight_layout()

plt.savefig(
    "lag_lead_compensator_bode_plot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()