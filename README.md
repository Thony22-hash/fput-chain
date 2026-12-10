# 1D FPUT-\(\beta\) Chain Simulation and Energy Recurrence

A computational physics project investigating nonlinear lattice dynamics through the Fermi–Pasta–Ulam–Tsingou (FPUT) \(\beta\)-model. The project implements a one-dimensional chain of coupled oscillators, numerical time integration using the Velocity Verlet method, and normal-mode analysis to investigate energy transfer and recurrence.

## Visual Overview

The animation illustrates the evolution of particle displacements in the nonlinear chain, starting from an initial sinusoidal displacement profile.

![FPUT Chain Animation](assets/Fput_animation.gif)

## 1. Theoretical Background

### 1.1 The FPUT-\(\beta\) Model

Consider a one-dimensional chain of \(N\) particles, each with mass \(m\), connected by nonlinear springs. The endpoints are fixed:

\[
x_0=x_{N+1}=0.
\]

The potential energy of the chain is

\[
V=\sum_{i=1}^{N+1}
\left[
\frac{1}{2}k(x_i-x_{i-1})^2
+\frac{1}{4}\beta(x_i-x_{i-1})^4
\right],
\]

where \(k\) is the linear spring constant and \(\beta\) controls the nonlinear contribution.

The total Hamiltonian is

\[
H=T+V
\]

with kinetic energy

\[
T=\frac{1}{2}m\sum_{i=1}^{N}\dot{x}_i^2.
\]

### 1.2 Equations of Motion

Applying Newton's second law gives

\[
m\ddot{x}_i =
k(x_{i+1}-2x_i+x_{i-1})
+\beta\left[
(x_{i+1}-x_i)^3
-(x_i-x_{i-1})^3
\right].
\]

These coupled nonlinear equations describe the motion of the particles and the transfer of energy through the chain.

### 1.3 Normal-Mode Analysis

For fixed boundary conditions, the particle displacements can be transformed into normal-mode coordinates using the discrete sine transform:

\[
Q_k =
\sqrt{\frac{2}{N+1}}
\sum_{j=1}^{N}
x_j\sin\left(\frac{\pi kj}{N+1}\right).
\]

The corresponding harmonic frequencies are

\[
\omega_k^2 =
\frac{4k}{m}
\sin^2\left(\frac{\pi k}{2(N+1)}\right).
\]

The harmonic energy associated with each mode is calculated as

\[
E_k =
\frac{1}{2}m\dot{Q}_k^2
+\frac{1}{2}m\omega_k^2Q_k^2.
\]

These modal energies provide a useful way to examine how energy initially concentrated in one mode becomes distributed among other modes. They represent a harmonic modal decomposition; the nonlinear interaction energy is not independently assigned to individual modes.

## 2. Numerical Method

The equations of motion are integrated using the **Velocity Verlet algorithm**, a second-order, time-reversible and symplectic integration method.

The algorithm advances particle positions and velocities through successive time steps while using the acceleration evaluated at the current and updated positions.

The implementation is tested for:
- Total mechanical energy conservation.
- Numerical convergence under time-step refinement.
- Correct acceleration and simulation output dimensions.
- Non-negative and finite modal energies.

## 3. Results and Analysis

### 3.1 Energy Conservation

The relative energy error is calculated as

\[
\epsilon(t)=
\frac{|E(t)-E(0)|}{|E(0)|}.
\]

The following figure illustrates the numerical energy error throughout the simulation.

![Energy Conservation](assets/Fput_energy_conservation.png)

### 3.2 Particle Displacements

The trajectories of selected particles illustrate the time-dependent motion of the nonlinear oscillator chain.

![Particle Displacements](assets/Fput_displacements.png)

### 3.3 Normal-Mode Energy Evolution

The evolution of energy in the first three normal modes illustrates the redistribution of energy from the initially excited mode and the recurrence phenomenon associated with the FPUT problem.

![Energy Recurrence](assets/Fput_recurrence.png)

## 4. Project Structure

```text
fput-chain/
│
├── assets/
│   ├── Fput_animation.gif
│   ├── Fput_energy_conservation.png
│   ├── Fput_displacements.png
│   └── Fput_recurrence.png
│
├── src/
│   ├── __init__.py
│   ├── fput_model.py
│   └── visualization.py
│
├── tests/
│   └── test_fput.py
│
├── main.py
├── requirements.txt
└── README.md
```

## 5. Installation and Usage

### Requirements

Python 3 and the packages listed in `requirements.txt` are required.

Install the dependencies using:

python -m pip install -r requirements.txt

Run the simulation

From the project root directory:

python main.py

The script runs the simulation, calculates mechanical and modal energies, generates the plots and creates the animation.

Run the tests

Execute the automated test suite with:

python -m pytest

The test suite covers the acceleration calculation, simulation outputs, energy calculation, modal energy calculation, energy conservation and numerical convergence.

6. Project Objectives

This project explores several important computational physics concepts:

Nonlinear coupled oscillator dynamics.

Hamiltonian systems and energy conservation.

Symplectic numerical integration.

Normal-mode transformations.

Nonlinear energy transfer and recurrence.

Numerical accuracy and convergence testing.

The implementation provides a computational framework for studying the relationship between nonlinear interactions and energy redistribution in a finite oscillator chain.
