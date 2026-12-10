# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 19:43:36 2026

@author: Ebiringa
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def plot_particle_displacements(t_eval, pos_history, selected_indices=[3,7,11], save_path='assets/fput_displacements.png'):
    """
    Plots and saves the physical trajectory of selected masses in the FPUT chain
    """
    plt.figure(figsize=(10,6))
    for idx in selected_indices:
        plt.plot(t_eval, pos_history[:, idx], label=f'Particle {idx + 1}')
        
    plt.title("FPUT Chain Particle Displacements Over Time")
    plt.xlabel("Time ($t$)")
    plt.ylabel("Displacemet ($x$)")
    plt.axhline(0, color='gray', linestyle='--', alpha=0.5)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()
    
def plot_energy_recurrence(t_eval, mode_energies, num_modes=3, save_path='assets/fput_recurrence.png'):
    """
    Plots and saves the normal mode energy recurrence spectrum
    """
    plt.figure(figsize=(10, 6))
    for k in range(num_modes):
        plt.plot(t_eval, mode_energies[:, k], label=f'Mode {k+1}', linewidth=1.5)
        
    plt.title("FPUT Paradox: Energy Recurrence in Normal Modes")
    plt.xlabel("Time ($t$)")
    plt.ylabel("Normal Mode Energy")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.show()
    
def plot_energy_conservation(t_eval, total_energies,save_path='assets/fput_energy_conservation.png'):
    """
    Plots the relative energy error over time.
    """
    initial_energy = total_energies[0]

    relative_error = (
        np.abs(total_energies - initial_energy)
        / abs(initial_energy)
    )

    # Avoid zero values on the logarithmic scale
    relative_error = np.maximum(
        relative_error, np.finfo(float).tiny
    )

    plt.figure(figsize=(10, 5))

    plt.semilogy(
        t_eval,
        relative_error,
        linewidth=1.2,
        label='Relative energy error'
    )

    plt.title("Energy Conservation: Velocity Verlet")
    plt.xlabel("Time ($t$)")
    plt.ylabel("Relative Energy Error")
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig(save_path, dpi=300)
    plt.show()
    plt.close()
    
def create_fput_animation(t_eval, pos_history, save_path='assets/fput_animation.gif', fps=30):
    """
    Creates and saves an animated GIF of the 1D FPUT chain vibrating over time
    """
    n_steps, n_particles = pos_history.shape
    
    #Include fixed boundaries (x_0 = 0 and x_{N+1} = 0)
    full_chain_len = n_particles + 2
    x_indices = np.arange(full_chain_len)
    
    fig, ax = plt.subplots(figsize=(10, 4))
    
    #Dynamic y-limits based on max displacement across the whole simulation
    max_disp = np.max(np.abs(pos_history))*1.2
    if max_disp == 0:
        max_disp = 1.0
        
    ax.set_xlim(-0.5, full_chain_len - 0.5)
    ax.set_ylim(-max_disp, max_disp)
    ax.set_title("1D FPUT Chain Wave Evolution")
    ax.set_xlabel("Particle Index ($i$)")
    ax.set_ylabel("Displacement ($x$)")
    ax.grid(True, alpha=0.3)
    
    line, = ax.plot([], [], 'o-', color='royalblue', lw=2, markersize=6)
    time_text = ax.text(0.02, 0.88, '', transform=ax.transAxes, fontsize=12, fontweight='bold')
    
    def init():
        line.set_data([], [])
        time_text.set_text('')
        return line, time_text
    
    def animate(i):
        #Build full chain with fixed endpoints at 0
        full_pos = np.zeros(full_chain_len)
        full_pos[1:n_particles+1] = pos_history[i, :]
        
        line.set_data(x_indices, full_pos)
        time_text.set_text(f'Time:{t_eval[i]:.1f}s')
        return line, time_text
    
    #Skip frames to keep file size reasonable if t_max is large
    frame_skip = max(1, n_steps // 300)
    frames = range(0, n_steps, frame_skip)
    
    ani = animation.FuncAnimation(fig, animate, init_func=init, frames=frames, interval=30, blit=True)
    
    #Save as GIF (requires Pillow installed)
    writer = animation.PillowWriter(fps=fps)
    ani.save(save_path, writer=writer)
    plt.close(fig)
    print(f"Animation saved successfully to {save_path}")
    
    
    
    
    
    
    
    
    
    
