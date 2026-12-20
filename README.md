# Classical-Compensator-Design-Using-Python
"Design and analysis of classical control systems with a focus on lag compensator design using Python Control Systems Library."
# Classical Compensator Design Using Python

## 1. Project Overview

This project focuses on the design, modelling and analysis of classical compensators using Python and the Python Control Systems Library.

The main objective is to investigate the performance of uncompensated and compensated control systems through mathematical modelling, numerical simulation and graphical analysis.

The completed exercises primarily focus on lag compensator design, parameter selection, frequency-domain analysis, stability evaluation and closed-loop response analysis.

## 2. Project Objectives

The major objectives of this project are:

- To develop transfer-function models of control systems.
- To understand the principles of classical compensation.
- To design lag compensators based on steady-state error specifications.
- To investigate the effect of compensator parameters on system performance.
- To analyse pole-zero locations of compensated systems.
- To study open-loop frequency response using Bode plots.
- To evaluate gain margin and phase margin.
- To compare compensated and uncompensated closed-loop step responses.
- To examine improvements in steady-state accuracy.

## 3. Project Implementation

The project is implemented using Python programming and the Python Control Systems Library.

The implementation involves:

- Defining uncompensated plant transfer functions.
- Calculating compensator parameters.
- Constructing lag compensator transfer functions.
- Developing compensated open-loop and closed-loop systems.
- Performing pole-zero analysis.
- Generating Bode magnitude and phase plots.
- Simulating unit step responses.
- Calculating stability margins and steady-state error constants.
- Comparing system performance under different design conditions.

## 4. Project Structure

The project is organized into the following folders:

```text
Classical-Compensator-Design-Using-Python/
│
├── Codes/
│   └── Python source files
│
├── Documentation/
│   └── README.md
│
├── Outputs/
│   └── Simulation graphs and plots
│
├── .gitignore
├── LICENSE
└── README.md
```

### Codes

Contains Python programs developed for compensator design, transfer-function modelling, simulation and control-system analysis.

### Documentation

Contains project documentation, explanations, design procedures and analysis of the implemented exercises.

### Outputs

Contains graphical results generated during simulation, including pole-zero plots, Bode plots and closed-loop step responses.
## 5. System Analysis

The project uses transfer-function modelling and computational techniques to investigate the behaviour of uncompensated and lag-compensated control systems.

The analysis includes:

- Modelling of uncompensated and compensated open-loop systems.
- Design of lag compensators using steady-state error specifications.
- Calculation of compensator parameters.
- Pole-zero location analysis.
- Open-loop Bode magnitude and phase response.
- Closed-loop unit step response.
- Comparison of compensated and uncompensated systems.
- Stability margin analysis (Gain Margin and Phase Margin).
- Steady-state error analysis.
- Investigation of the effect of different compensator parameter values.

## 6. Python Libraries

The following Python libraries are used:

```python
import numpy as np
import matplotlib.pyplot as plt
import control as ct
```

- NumPy – Numerical computations.
- Matplotlib – Plotting and visualization.
- Python Control Systems Library – Transfer-function modelling, frequency response, stability analysis and time-domain simulation.

## 7. Future Development

Possible extensions of this project include:

- Lead compensator design and analysis.
- Lag-Lead compensator design and analysis.
- Root-locus-based compensator design.
- Comparative performance analysis of Lead, Lag and Lag-Lead compensators.
- Comparison of classical compensators with PID controllers.

## 8. Conclusion

This project demonstrates the application of Python-based computational tools for classical control-system analysis and lag compensator design.

Through a series of exercises, the project provides practical experience in transfer-function modelling, compensator parameter selection, pole-zero analysis, frequency-domain analysis, stability evaluation, steady-state error improvement and closed-loop time-domain simulation.

The results illustrate how lag compensation can improve steady-state accuracy while maintaining the overall stability of a control system.
