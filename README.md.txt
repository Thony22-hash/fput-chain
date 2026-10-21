# 1D FPUT-$\beta$ Chain Simulation & Energy Recurrence

A rigorous computational physics implementation of the Fermi-Pasta-Ulam-Tsingou (FPUT) $\beta$-model, demonstrating non-linear lattice dynamics, symplectic time-integration, and normal mode energy recurrence.


## Visual Overview: Non-Linear Wave Evolution
The animation below depicts the spatial displacement profile of the 1D particle chain over time. Notice how the Initial sinusoidal wave distorts and undergoes non-linear amplitude modulation due to anharmonic forces rather than simply damping out.

![FPUT Chain Animation](assets/fput_animation.gif)


## Theoretical Foundation & Physics Derivations

### 1. The FPUT-$\beta$ Hamiltonian & Potential
Consider $N$ masses (each of mass $m$) arranged in a 1D chain with fixed boundary conditions ($x_0 = 0$ and $x_{N+1} = 0$). The total potential energy $V$ incorporates both a linear harmonic spring term ($k$) and a cubic non-linear anharmonic term ($\beta$):

$$V = \sum_{i=1}^{N+1} \left[ \frac{1}{2} k (x_i – x_{i-1})^2 + \frac{1}{4} \beta (x_i – x_{i-1})^4 \right]$$

### 2. Equations of Motion
Applying Newton’s second law, the force on the $i$-th particle is given by the negative spatial derivative of the potential:

$$F_i = -\frac{\partial V}{\partial x_i} = -\left( \frac{\partial V}{\partial x_i} - \frac{\partial V}{\partial x_{i+1}} \right)$$

This yields the coupled differential equations of motion governing the chain:

$$m \ddot{x}_i = k (x_{i+1} – 2x_i + x_{i-1}) + \beta \left[ (x_{i+1} – x_i)^3 – (x_i – x_{i-1})^3 \right]$$

### 3. Normal Mode Analysis (Discrete Sine Transform)
To analyze spectral energy distribution, real-space coordinates $x_j$ are projected into normal mode amplitudes $Q_k$ using the Discrete Sine Transform (DST):

$$Q_k = \sqrt{\frac{2}{N+1}} \sum_{j=1}^{N} x_j \sin\left(\frac{\pi k j}{N+1}\right), \quad k = 1, 2, \dots, N$$

The energy $E_k$ assigned to the $k$-th normal mode is defined via its kinetic and potential modal components:

$$E_k = \frac{1}{2} \dot{Q}_k^2 + \frac{1}{2} \omega_k^2 Q_k^2$$


## Project Structure
```text
fput-chain/
│
|── assets/                  # Visual assets and simulation outputs
│   |── fput_animation.gif               # Animated spatial wave profile
│   |── fput_energy_conservation.png     # Symplectic stability proof
│   |── fput_displacements.png           # Particle trajectory history
│   └── fput_recurrence.png              # Spectral mode energy spectrum
│
|── src/                     # Core codebase
│   |── __init__.py
│   |── fput_model.py        # Physics engine, Velocity Verlet, and DST analysis
│   └── visualization.py     # Modular plotting and GIF animation generators
│
|── tests/                   # Automated validation suite
│   └── test_fput.py         # Pytest assertions for dimensions and constraints
│
|── main.py                  # Root orchestration entry point
|── requirements.txt         # Project dependencies
└── README.md

## Results & Physical Validation
### 1. Total Mechanical Energy Conservation
Simulated using the symplectic Velocity Verlet algorithm, verifying that total mechanical energy (E = T + V) remains strictly bounded without artificial drift:
![Energy Conservation](assets/fput_energy_conservation.png)
### 2. Particle Displacements Over Time
Tracks the bounded spatial trajectories of selected masses in the chain, illustrating non-linear envelope modulation:
![Particle Displacements](assets/fput_displacements.png)
### 3. Energy Recurrence (The FPUT Paradox)
Exclusively exciting Mode 1 at t=0 demonstrates the non-linear coupling: energy cascades into higher odd harmonics (like Mode 3) before exhibiting a near-complete return (recurrence) to Mode 1:
![Energy Recurrence](assets/fput_recurrence.png)

## Getting Started
### Prerequisites
Install the required scientific packages:
pip install -r requirements.txt
### Running the Simulation
Execute the main orchestration script from the root directory to run the engine, export plots, and compile the GIF animation:
python main.py
### Running the Test Suite
Verify mathematical and structural integrity using pytest:
python -m pytest



 
