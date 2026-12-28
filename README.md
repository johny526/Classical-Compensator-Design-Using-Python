# Classical Compensator Design and Analysis Using Python

## 1. Project Overview

This project focuses on the design, analysis, and simulation of classical compensators for feedback control systems using Python.

The primary objective is to investigate the effect of compensator design on system stability, transient response, frequency response, and steady-state performance.

The project includes the implementation of three classical compensators:

- Lag Compensator
- Lead Compensator
- Lag-Lead Compensator

The Python simulation programs are used to analyze transfer functions, pole-zero locations, Bode plots, root locus plots, closed-loop step responses, and stability margins.

The performance of compensated and uncompensated control systems is evaluated using both time-domain and frequency-domain specifications.

## 2. Project Objectives

- Understand the fundamental concepts of classical compensator design.
- Develop transfer functions of compensated control systems.
- Analyze poles and zeros using pole-zero plots.
- Study frequency-domain characteristics using Bode plots.
- Investigate closed-loop performance using step response analysis.
- Evaluate stability using gain margin and phase margin.
- Compare compensated and uncompensated system performance.
- Calculate rise time, settling time, and percentage overshoot.
- Study the effects of Lag, Lead, and Lag-Lead compensators on system performance.

## 3. Compensators Studied

### 3.1 Lag Compensator

The Lag compensator is used to improve steady-state accuracy by increasing low-frequency loop gain.

A typical Lag compensator transfer function is:

```text
Gc(s) = K(s + z)/(s + p)
```

where:

```text
0 < p < z
```

The study includes:

- Transfer function development.
- Pole and zero locations.
- Selection of compensator parameters.
- Bode plot analysis.
- Closed-loop step response.
- Stability margin calculations.
- Performance comparison for different compensator parameters.

### 3.2 Lead Compensator

The Lead compensator is used to improve transient response and increase the phase margin of a feedback control system.

A typical Lead compensator transfer function is:

```text
Gc(s) = K(s + z)/(s + p)
```

where:

```text
0 < z < p
```

The study includes:

- Lead compensator transfer function development.
- Pole-zero analysis.
- Frequency response analysis.
- Bode plot analysis.
- Root locus analysis.
- Closed-loop step response.
- Evaluation of stability margins.
- Performance comparison between compensated and uncompensated systems.

Five stages of Lead compensator implementation are included in the Codes folder.

### 3.3 Lag-Lead Compensator

The Lag-Lead compensator combines the advantages of Lag and Lead compensation.

The Lag section primarily improves steady-state accuracy, while the Lead section improves transient response and relative stability.

A typical Lag-Lead compensator transfer function is:

```text
Gc(s) = K[(s + z1)(s + z2)]/[(s + p1)(s + p2)]
```

The study includes:

- Lag-Lead compensator transfer function development.
- Pole-zero analysis.
- Bode magnitude and phase response.
- Closed-loop step response.
- Gain margin and phase margin calculations.
- Stability analysis.
- Comparison of compensated and uncompensated system performance.

Four stages of Lag-Lead compensator implementation are included in the Codes folder.

## 4. Tools and Technologies

- Python
- NumPy
- SciPy
- Matplotlib
- Python Control Systems Library (python-control)

## 5. Analysis and Simulation

The Python programs developed in this project are used to investigate:

- Transfer function representation.
- Pole-zero analysis.
- Bode magnitude and phase response.
- Root locus analysis.
- Closed-loop step response.
- Transient performance specifications.
- Gain margin and phase margin.
- Comparative analysis of compensated and uncompensated systems.

## 6. Simulation Results

The Outputs folder contains simulation graphs for the three compensators.

### Lag Compensator

Multiple simulation graphs are included for Lag compensator exercises.

### Lead Compensator

- Bode plot
- Root locus plot
- Closed-loop step response

### Lag-Lead Compensator

- Pole-zero plot
- Bode plot
- Closed-loop step response

## 7. Repository Structure

```text
Classical-Compensator-Design-Using-Python/
│
├── Codes/
│   ├── Lag compensator Python programs
│   ├── Lead compensator Python programs
│   ├── Lag-Lead compensator Python programs
│   └── README.md
│
├── Documentation/
│   └── README.md
│
├── Outputs/
│   ├── Lag compensator simulation graphs
│   ├── Lead compensator simulation graphs
│   ├── Lag-Lead compensator simulation graphs
│   └── README.md
│
├── README.md
├── LICENSE
└── .gitignore
```

## 8. Project Folders

- [Python Source Codes](Codes/)
- [Simulation Outputs](Outputs/)
- [Project Documentation](Documentation/)

## 9. How to Run the Programs

### Install Required Libraries

Install the required Python libraries using pip:

```bash
pip install numpy scipy matplotlib control
```

### Run a Python Program

Navigate to the Codes folder and execute the required Python program.

Example:

```bash
python lead_compensator_stage5.py
```

Similarly, individual Lag and Lag-Lead compensator programs can be executed using Python.

## 10. Learning Outcomes

Through this project, practical experience is gained in:

- Classical control system analysis.
- Lag compensator design.
- Lead compensator design.
- Lag-Lead compensator design.
- Frequency-domain analysis.
- Time-domain performance evaluation.
- Root locus analysis.
- Stability margin analysis.
- Python-based engineering simulation.
- Engineering problem solving using computational tools.

## 11. Future Scope

The project can be extended to include:

- Root locus-based compensator design.
- Comparative evaluation of Lag, Lead, and Lag-Lead compensators.
- Comparative evaluation of classical compensators and PID controllers.
- Automated compensator design using Python.
- MATLAB and Simulink implementation.
- State-space controller design.

## 12. Author

**Johnykutty K. S.**

Electronics and Communication Engineering | Medical Electronics

Areas of Interest:

- Control Systems
- Signal Processing
- Python-Based Engineering Simulation
- Electronics Engineering

GitHub: https://github.com/johny526

Engineering Portfolio: https://github.com/johny526/Engineering_Portfolio
