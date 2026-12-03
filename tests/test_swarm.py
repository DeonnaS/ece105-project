"""Tests for pso/swarm.py. From the project folder, run:  pytest
Part 2 adds tests here."""
import numpy as np
import pytest
from pso import Swarm, Booth


# given: the dunder methods
def test_len_and_repr():
    swarm = Swarm(Booth(), n_particles=12, seed=1)
    assert len(swarm) == 12
    assert repr(swarm).startswith("Swarm(Booth(dim=2), n_particles=12, t=0, best=")


# given: one step, and the shapes of the swarm's arrays
def test_one_step():
    swarm = Swarm(Booth(), n_particles=12, seed=1)
    swarm.step()
    assert swarm.X.shape == (12, 2)
    assert swarm.p_val.shape == (12,)
    assert swarm.t == 1
    assert len(swarm.history) == 2

def test_in_bounds():
    """Check that particle positions and velocities stay within bounds."""
    from pso import Swarm, Rastrigin

    f = Rastrigin(dim=3)
    swarm = Swarm(f, seed=1)

    for _ in range(50):
        swarm.step()

        assert np.all(swarm.X >= f.lower)
        assert np.all(swarm.X <= f.upper)

        assert np.all(swarm.V >= -swarm.v_max)
        assert np.all(swarm.V <= swarm.v_max)

def test_finds_sphere_minimum():
    """Check that the swarm finds a point near the Sphere minimum."""
    from pso import Swarm, Sphere

    swarm = Swarm(Sphere(dim=2), seed=1)
    x, value = swarm.run(100)

    assert value < 1e-8
    assert np.all(np.abs(x) < 1e-4)

def test_best_returns_copy():
    """Changing the returned position should not change the swarm."""
    from pso import Swarm, Sphere

    swarm = Swarm(Sphere(dim=2), seed=1)

    x, value = swarm.best()
    original = swarm.P[swarm.g].copy()

    x[0] = 999.0

    assert np.array_equal(swarm.P[swarm.g], original)

def test_personal_best_not_worse():
    """Each personal best should be no worse than the current position."""
    from pso import Swarm, Rastrigin

    swarm = Swarm(Rastrigin(dim=3), seed=1)

    for _ in range(50):
        swarm.step()

        current_values = swarm.f(swarm.X)

        assert np.all(swarm.p_val <= current_values)