# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 14:01:29 2026

@author: Ebiringa
"""
import numpy as np

def get_fput_accel(pos, k=1.0, beta=1.0, mass=1.0):
    """
    Calculates the acceleration for each particle in the 1D FPUT chain
    with fixed boundaries using standard procedural functions
    
    Parameters:
    - pos: array of particle positions (length N)
    - k: linear spring constant
    - beta: non-linear cubic spring constant
    - mass: mass of each particle
    
    Returns:
    - accel: array of accelerations (length N)
    """
    N = len(pos)
    
    #Fixed boundary conditions: x_0 = 0 and x_{N+1} = 0
    #We create an extended array X to easily handle boundaries
    X = np.zeros(N+2)
    X[1:N+1] = pos
    
    accel = np.zeros(N)
    for i in range(1, N+1):
        #Left and right spring extensions
        delta_left = X[i] - X[i-1]
        delta_right = X[i+1] - X[i]
        
        #FPUT-beta force law: F = k*delta + beta*delta^3
        force_left = k*delta_left + beta*(delta_left**3)
        force_right = k*delta_right + beta*(delta_right**3)
        
        #Newton's second law: a = F_net/m
        accel[i-1] = (force_right - force_left)/mass
    return accel

def run_fput_simulation(n_particles, t_max, dt, k=1.0, beta=1.0, mass=1.0):
    """
    Simulates the FPUT chain over time using the velocity verlet algorithm
    Parameters:
    - n_particles: number of internal masses (N)
    - t_max: total simulation time
    - dt: time step size
    - k, beta, mass: physical constants
    
    Returns:
    - t_eval: array of time steps 
    - pos_history: 2D array of positions over time (shape: n_steps x n_particles)
    """
    #Setup time array 
    n_steps = int(round(t_max / dt)) + 1
    t_eval = np.arange(n_steps) * dt
    #Initialize arrays for positions and velocities
    #Let's excite a specific initial condition: Pure Mode 1 (sine wave profile)
    pos = np.zeros(n_particles)
    for i in range(1, n_particles + 1):
        pos[i-1] = np.sin(np.pi*i/(n_particles + 1))
        
    vel = np.zeros(n_particles)     #Start from rest
        
    #Storage history for plotting later
    pos_history = np.zeros((n_steps, n_particles))
    vel_history = np.zeros((n_steps, n_particles))
    pos_history[0, :] = pos
    vel_history[0, :] = vel
        
    #Initial acceleration
    accel = get_fput_accel(pos, k, beta, mass)
        
    #Time-stepping loop (Velocity Verlet)
    for step in range(1, n_steps):
        # 1. Update positions: x(t + dt) = x(t) + v(t)*dt + 0.5*a(t)*dt^2
        vel += 0.5*accel*dt
        pos += vel*dt
            
        # 2. Calculate new accelertations at updated positions
        accel_new = get_fput_accel(pos, k, beta, mass)
            
        # 3. Update velocities: v(t + dt) = v(t) + 0.5*(a(t) + a(t + dt))*dt
        vel += 0.5*accel_new*dt
            
        # Save state for this step
        pos_history[step, :] = pos
        vel_history[step, :] = vel

        # Update acceleration for the next time step
        accel = accel_new
            
    return t_eval, pos_history, vel_history

def compute_mode_energies(pos_history, vel_history, k=1.0, mass=1.0):
    """
    Calculates the harmonic energy associated with each
    normal mode of the FPUT chain.
    """
    n_steps, n_particles = pos_history.shape

    # Normalized eigenvectors for fixed boundary conditions
    i = np.arange(1, n_particles + 1)
    modes = np.arange(1, n_particles + 1)

    eigenvectors = np.sqrt(2 / (n_particles + 1)) * np.sin(
        np.pi * np.outer(i, modes) / (n_particles + 1)
    )

    # Normal-mode frequencies
    omega_squared = (
        4 * k / mass *
        np.sin(np.pi * modes / (2 * (n_particles + 1)))**2
    )

    # Transform positions and velocities into normal coordinates
    q = pos_history @ eigenvectors
    q_dot = vel_history @ eigenvectors

    # Calculate harmonic energy of each mode
    mode_energies = (
        0.5 * mass * q_dot**2
        + 0.5 * mass * omega_squared * q**2
    )

    return mode_energies


    

def compute_total_energy(pos_history, vel_history, k=1.0, beta=1.0, mass=1.0):
    """
    Computes total mechanical energy (kinetic + potential)
    at every time step.
    """
    n_steps, n_particles = pos_history.shape
    total_energies = np.zeros(n_steps)

    for step in range(n_steps):
        pos = pos_history[step]
        vel = vel_history[step]

        # Kinetic energy
        kinetic = 0.5 * mass * np.sum(vel**2)

        # Fixed boundary conditions
        X = np.zeros(n_particles + 2)
        X[1:-1] = pos

        # Potential energy from all springs
        delta = np.diff(X)

        potential = np.sum(
            0.5 * k * delta**2 +
            0.25 * beta * delta**4
        )

        total_energies[step] = kinetic + potential

    return total_energies

    
    
    
    
    
    
    
    
    
    
    
    