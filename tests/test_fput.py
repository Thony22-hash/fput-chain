
import numpy as np

from src.fput_model import (
    get_fput_accel,
    run_fput_simulation,
    compute_total_energy,
    compute_mode_energies
)


def test_get_fput_accel_shape():
    n_particles = 16
    pos = np.zeros(n_particles)

    accel = get_fput_accel(pos)

    assert accel.shape == (n_particles,)


def test_run_fput_simulation_outputs():
    n_particles = 16
    t_max = 1.0
    dt = 0.1

    t_eval, pos_history, vel_history = run_fput_simulation(
        n_particles, t_max, dt
    )

    n_steps = t_eval.shape[0]

    assert pos_history.shape == (n_steps, n_particles)
    assert vel_history.shape == (n_steps, n_particles)


def test_compute_total_energy():
    n_steps = 5
    n_particles = 16

    pos_history = np.zeros((n_steps, n_particles))
    vel_history = np.ones((n_steps, n_particles))

    energies = compute_total_energy(pos_history, vel_history)

    assert energies.shape == (n_steps,)
    assert np.all(np.isfinite(energies))



def test_compute_mode_energies():
    n_steps = 5
    n_particles = 16

    pos_history = np.zeros((n_steps, n_particles))
    vel_history = np.zeros((n_steps, n_particles))

    mode_energies = compute_mode_energies(
        pos_history, vel_history
    )

    assert mode_energies.shape == (n_steps, n_particles)
    assert np.all(mode_energies >= 0)
    assert np.all(np.isfinite(mode_energies))
    
    

def test_energy_conservation():
    """
    Check that the Velocity Verlet method
    approximately conserves total mechanical energy.
    """
    n_particles = 16
    t_max = 10.0
    dt = 0.01

    t_eval, pos_history, vel_history = run_fput_simulation(
        n_particles, t_max, dt, k=1.0, beta=5.0
    )

    energies = compute_total_energy(
        pos_history, vel_history, k=1.0, beta=5.0
    )

    relative_error = np.max(
        np.abs(energies - energies[0])
    ) / abs(energies[0])
    
    
    print("Initial energy:", energies[0])
    print("Final energy:", energies[-1])
    print("Minimum energy:", np.min(energies))
    
    assert relative_error < 1e-5
    
    
def test_velocity_verlet_convergence():
    n_particles = 16
    t_max = 1.0

    _, pos_coarse, _ = run_fput_simulation(
        n_particles, t_max, 0.04, beta=5.0
    )

    _, pos_medium, _ = run_fput_simulation(
        n_particles, t_max, 0.02, beta=5.0
    )

    _, pos_fine, _ = run_fput_simulation(
        n_particles, t_max, 0.01, beta=5.0
    )

    error_coarse = np.linalg.norm(
        pos_coarse[-1] - pos_medium[-1]
    )

    error_fine = np.linalg.norm(
        pos_medium[-1] - pos_fine[-1]
    )

    order = np.log2(error_coarse / error_fine)

    print("Estimated convergence order:", order)

    assert 1.8 < order < 2.2