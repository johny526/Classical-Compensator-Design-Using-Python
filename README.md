# Classical Compensator Design and Analysis Using Python

## 1. Project Overview

This project focuses on the analysis and design of classical compensators for feedback control systems using Python.

The primary objective is to study the effect of compensator design on system stability, transient response, and steady-state performance through mathematical analysis, numerical computation, and graphical simulation.

The current implementation concentrates on **Lag Compensator Design and Analysis**.

## 2. Project Objectives

- Understand the fundamental concepts of classical compensator design.
- Develop transfer functions of compensated control systems.
- Analyze poles and zeros using pole-zero plots.
- Study frequency-domain characteristics using Bode plots.
- Investigate closed-loop performance using step response analysis.
- Evaluate stability using gain margin and phase margin.
- Compare compensated and uncompensated system performance.
- Calculate important time-domain specifications such as rise time, settling time, and percentage overshoot.

## 3. Compensator Studied

### Lag Compensator

The project implements lag compensator design and analysis.

A typical lag compensator transfer function is:

Gc(s) = (s + z) / (s + p)

where p is smaller than z for a conventional lag compensator.

The study includes:

- Transfer function development.
- Pole and zero locations.
- Selection of compensator parameters.
- Bode plot analysis.
- Closed-loop step response.
- Stability margin calculations.
- Performance comparison for different compensator parameters.

## 4. Tools and Technologies

- Python
- NumPy
- Matplotlib
- Python Control Systems Library (python-control)
- SciPy

## 5. Analysis and Simulation

The Python programs developed in this project are used to investigate:

- Transfer function representation.
- Pole-zero analysis.
- Bode magnitude and phase response.
- Closed-loop step response.
- Transient performance specifications.
- Gain margin and phase margin.
- Comparative analysis of compensated and uncompensated systems.

## 6. Repository Structure
Classical-Compensator-Design-Using-Python/
│
├── Codes/
│   ├── README.md
│   ├── compensator_1.py
│   ├── compensator_stage1_exercise2.py
│   ├── compensator_stage1_exercise3.py
│   ├── compensator_stage2_exercise*.py
│   ├── compensator_stage3_exercise*.py
│   └── lagcompensator_exercise*.py
│
├── Documentation/
│   └── README.md
│
├── Outputs/
│   ├── README.md
│   └── Lag compensator simulation graphs (.png)
│
├── README.md
├── LICENSE
└── .gitignore


## 7. Learning Outcomes

Through this project, practical experience is gained in:

- Classical control system analysis.
- Lag compensator design.
- Frequency-domain analysis.
- Time-domain performance evaluation.
- Stability analysis.
- Python-based engineering simulation.

## 8. Future Scope

The project can be extended to include:

- Lead compensator design and analysis.
- Lag-Lead compensator design.
- Root locus-based compensator design.
- Comparative evaluation of classical compensators and PID controllers.

## 9. Author

**Johnykutty K. S.**

Electronics and Communication Engineering | Medical Electronics

Areas of Interest:
- Control Systems
- Signal Processing
- Python-Based Engineering Simulation
- Electronics Engineering

GitHub: https://github.com/johny526
