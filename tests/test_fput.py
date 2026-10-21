import numpy as np
import pytest
from src.fput_model import (
    get_fput_accel,
    run_fput_simulation,
    compute_total_energy,
    compute_mode_energies
    )

def test_get_fput_accel_shape():
    """
    Ensure the acceleration function returns the correct dimensions for all masses
    """
    n_particles = 16
    pos = np.zeros(n_particles)
    accel = get_fput_accel(pos)
    assert accel.shape == (n_particles,)
    
def test_run_fput_simulation_outputs():
    """
    Ensure the simulation routine returns correct time steps and sgtate history shapes
    """
    n_particles = 16
    t_max = 1.0
    dt = 0.1
    t_eval, pos_history, vel_history = run_fput_simulation(n_particles, t_max, dt)
    
    n_steps = t_eval.shape[0]
    assert pos_history.shape == (n_steps, n_particles)
    assert vel_history.shape == (n_steps, n_particles)
    
def test_compute_total_energy():
    """
    Ensure total mechanical energy calculation outputs a 1D array of correct length with valid values
    """
    n_steps = 5
    n_particles = 16
    pos_history = np.zeros((n_steps, n_particles))
    vel_history = np.ones((n_steps, n_particles))   #Non-zero constant velocity
    
    energies = compute_total_energy(pos_history, vel_history)
    assert energies.shape == (n_steps,)
    assert np.all(np.isfinite(energies))    #Checks that no NaNs or infinities were produced 
    
    def test_compute_mode_energies():
        """
        Ensure the normal mode energy calculation outputs correct dimensions and non-negative values
        """
        n_steps = 5
        n_particles = 16
        base_pos = np.sin(np.pi*np.arange(1, n_particles + 1)/(n_particles + 1))
        pos_history = np.tile(base_pos, (n_steps, 1))
        
        mode_energies = compute_mode_energies(pos_history, n_particles)
        assert mode_energies.shape == (n_steps, n_particles)
        assert np.all(mode_energies >= 0)   #Energies cannot be negative


















