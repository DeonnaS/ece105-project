import pytest
from pso import Swarm, Sphere, LinearInertiaSwarm


def test_linear_inertia_schedule():
    """Check that the inertia weight decreases correctly."""
    swarm = LinearInertiaSwarm(Sphere(2), seed=1)

    for t, expected in [
        (0, 0.9),
        (100, 0.65),
        (200, 0.4),
        (250, 0.4),
    ]:
        swarm.t = t
        assert swarm.inertia() == pytest.approx(expected)


def test_linear_inertia_inheritance():
    """Check that LinearInertiaSwarm inherits from Swarm."""
    swarm = LinearInertiaSwarm(Sphere(2), seed=1)

    assert isinstance(swarm, Swarm)
    assert repr(swarm).startswith("LinearInertiaSwarm(")