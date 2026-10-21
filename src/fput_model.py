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
    t_eval = np.arange(0, t_max, dt)
    n_steps = len(t_eval)
    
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
            
        #Save state for this step
        pos_history[step, :] = pos
        vel_history[step, :] = vel
            
    return t_eval, pos_history, vel_history

def compute_mode_energies(pos_history, n_particles):
    """
    Transforms real-space particle positions into normal mode coordinates to track how energy sloshes b/w different frequencies
    """
    n_steps = pos_history.shape[0]
    mode_energies = np.zeros((n_steps, n_particles))
    
    
    for step in range(n_steps):
        pos = pos_history[step, :]
        for k in range(1, n_particles + 1):
            #Discrete sine transform projection for mode k
            mode_amplitude = 0.0
            for i in range(1, n_particles + 1):
                mode_amplitude += pos[i-1]*np.sin(np.pi*k*i/(n_particles + 1))
                
            #Storing the squared amplitude as a proxy for for mode energy
            mode_energies[step, k-1] = mode_amplitude**2
            
    return mode_energies

def compute_total_energy(pos_history, vel_history, k=1.0, beta=1.0, mass=1.0):
    """
    Computes total mechanical energy (kinetic + potential) at each step to check stability
    """
    n_steps = pos_history.shape[0]
    n_particles = pos_history.shape[1]
    total_energies = np.zeros(n_steps)
    
    for step in range(n_steps):
        pos = pos_history[step, :]
        vel = vel_history[step, :]
        
        kinetic = 0.5*mass*np.sum(vel**2)
        
        X = np.zeros(n_particles + 2)
        X[1:n_particles + 1] = pos
        
        potential = 0.0
        for i in range(1, n_particles + 2):
            delta = X[i] - X[i-1]
            potential += 0.5*k*(delta**2) + 0.25*beta*(delta**4)
            
            total_energies[step] = kinetic + potential
            
            return total_energies

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    