# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 15:21:03 2026

@author: Ebiringa
"""

import numpy as np
import matplotlib.pyplot as plt

#Import our core analysis functions from fput_model
from src.fput_model import run_fput_simulation, compute_mode_energies, compute_total_energy

#Import visualization functions from visualization.py
from src.visualization import plot_particle_displacements, plot_energy_recurrence, plot_energy_conservation, create_fput_animation

def main():
    #Set up simulation parameters 
    n_particles = 16
    t_max = 600.0
    dt = 0.01
    
    print("Running FPUT simulation...")
    t_eval, pos_history, vel_history = run_fput_simulation(n_particles, t_max, dt, k=1.0, beta=5.0)
    
    #Check energy conservation (Numerical stability)
    print("Computing total mechanical energy...")
    total_energies = compute_total_energy(pos_history, vel_history, k=1.0, beta=5.0)
    
    plot_energy_conservation(t_eval, total_energies)
    
    #Visualize particle displacements
    print("Generating particle displacement plot...")
    plot_particle_displacements(t_eval, pos_history, selected_indices=[3,7,11])
    
    #Compute normal mode energies
    print("Computing normal mode energies...")
    mode_energies = compute_mode_energies(
    pos_history, vel_history, k=1.0
    )
    
    #Visualize energy recurrence
    print("Generating energy recurrence plot...")
    plot_energy_recurrence(t_eval, mode_energies, num_modes=3)
    
    print("Generating FPUT chain animation GIF...")
    create_fput_animation(t_eval, pos_history)
    
if __name__ == "__main__":
    main()



















