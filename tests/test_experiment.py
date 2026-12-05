import numpy as np
import pytest

from pso import Swarm, Sphere, run_trials, summarize


def test_run_trials():
    histories = run_trials(Swarm, Sphere(2), [1, 2, 3], 50)

    assert histories.shape == (3, 51)

    swarm = Swarm(Sphere(2), seed=1)
    swarm.run(50)

    assert np.allclose(histories[0], swarm.history)


def test_summarize():
    histories = np.array([
        [5, 2, 1],
        [4, 4, 0.00003],
        [9, 3, 3]
    ])

    result = summarize(histories, 0)

    assert result["mean"] == pytest.approx((1 + 0.00003 + 3) / 3)
    assert result["median"] == pytest.approx(1.0)
    assert result["std"] == pytest.approx(np.std([1, 0.00003, 3]))
    assert result["success"] == pytest.approx(1 / 3)