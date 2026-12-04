"""Tests for pso/functions.py. From the project folder, run:  pytest
(pyproject.toml tells pytest to look in tests/, and where to find pso.)
Part 2 adds tests here; so does Part 3a, for Ackley and Rosenbrock."""
import numpy as np
import pytest
from pso import Sphere, Booth, Rastrigin


# given: values worked out by hand
def test_booth_by_hand():
    f = Booth()
    # at (0, 0): (0 + 0 - 7)^2 + (0 + 0 - 5)^2 = 49 + 25 = 74
    # at (1, 3): (1 + 6 - 7)^2 + (2 + 3 - 5)^2 = 0
    assert f([[0, 0], [1, 3]]) == pytest.approx([74, 0])


def test_sphere_by_hand():
    f = Sphere(dim=3)
    assert f([1, 2, 3]) == pytest.approx([14])     # one point: 1 + 4 + 9

def test_known_minimum():
    from pso import Sphere, Booth, Rastrigin

    for f in [Sphere(3), Booth(), Rastrigin(4)]:
        result = f(f.x_min)
        assert result[0] == pytest.approx(f.f_min)

def test_one_value_per_row():
    from pso import Sphere, Booth, Rastrigin

    rng = np.random.default_rng(42)

    for f in [Sphere(3), Booth(), Rastrigin(4)]:
        X = rng.uniform(f.lower, f.upper, size=(7, f.dim))
        values = f(X)
        assert values.shape == (7,)

def test_history_never_increases():
    """The best fitness should never increase."""
    from pso import Swarm, Rastrigin

    swarm = Swarm(Rastrigin(dim=3), seed=1)

    for _ in range(50):
        swarm.step()

    assert len(swarm.history) == 51

    for i in range(50):
        assert swarm.history[i + 1] <= swarm.history[i]

def test_same_seed_same_result():
    """Same seed gives identical histories; different seed changes them."""
    from pso import Swarm, Rastrigin

    f = Rastrigin(dim=3)

    swarm1 = Swarm(f, seed=1)
    swarm2 = Swarm(f, seed=1)
    swarm3 = Swarm(f, seed=2)

    for _ in range(20):
        swarm1.step()
        swarm2.step()
        swarm3.step()

    assert np.array_equal(swarm1.history, swarm2.history)
    assert not np.array_equal(swarm1.history, swarm3.history)

def test_ackley():
    from pso import Ackley

    f = Ackley()
    assert f([0, 0])[0] == pytest.approx(0.0, abs=1e-12)
    assert f([1, 1])[0] == pytest.approx(3.62538494)

    f5 = Ackley(dim=5)
    assert f5(f5.x_min)[0] == pytest.approx(0.0, abs=1e-12)
    assert f5(np.zeros((7, 5))).shape == (7,)

def test_rosenbrock():
    from pso import Rosenbrock

    f = Rosenbrock()
    assert f([0, 0])[0] == pytest.approx(1.0)
    assert f([-1, 1])[0] == pytest.approx(4.0)
    assert f([2, 2])[0] == pytest.approx(401.0)

    f5 = Rosenbrock(dim=5)
    assert f5(f5.x_min)[0] == pytest.approx(0.0)
    assert f5(np.zeros((7, 5))).shape == (7,)