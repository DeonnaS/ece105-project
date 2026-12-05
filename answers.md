# Answers: Part 1 (reading the code) and Part 2's broken-on-purpose test

Your name:Deonna Shapley

Answer below each question, in your own words. Where a question asks you to quote code, copy the
line(s) from the file and give the file and line number, like `pso/swarm.py:60`. You may use an AI
tool to help you read the code (log it in `ai_log.md`), but check every claim against the code, and
run the code to check it.

## 1.1 The update rule (4 points)

In `Swarm.step`, the new velocity is the sum of three terms: **inertia** (keep moving), **cognitive**
(toward the particle's own best position), and **social** (toward the swarm's best position). Quote
the code for each term. What are the default values of `w`, `c1`, and `c2`? For `Rastrigin(dim=2)`,
what is `v_max`, and what does it limit?


        self.w = w                      # inertia weight: how much velocity carries over
        self.c1 = c1                    # cognitive: pull toward the particle's own best
        self.c2 = c2                    # social: pull toward the swarm's best
33-35
 def __init__(self, f, n_particles=30, w=0.729, c1=1.49445, c2=1.49445, seed=None):
31
self.V = (self.inertia() * self.V
                  + self.c1 * r1 * (self.P - self.X)
                  + self.c2 * r2 * (p_g - self.X))
65-67
      self.v_max = 0.2 * (f.upper - f.lower)   
37
## 1.2 Shapes and broadcasting (4 points)

For `swarm = Swarm(Rastrigin(dim=5), n_particles=30)`, give the shape of each of these inside `step`:
`self.X`, `self.V`, `r1`, `self.P`, `self.p_val`, `p_g`, `p_g - self.X`, `values`, `better`, and
`self.P[better]` (for the last one, say what its shape depends on). Then explain how `p_g - self.X`
works, though the two arrays have different shapes. Check your shapes by printing them.


    the shapes are

- `self.X`: (30, 5)
- `self.V`: (30, 5)
- `r1`: (30, 5)
- `self.P`: (30, 5)
- `self.p_val`: (30,)
- `p_g`: (5,)
- `p_g - self.X`: (30, 5)
- `values`: (30,)
- `better`: (30,)
- `self.P[better]`: (k, 5), where k is the number of particles whose positions improved.

NumPy allows `p_g - self.X` to work because `p_g` has five coordinates, while `self.X` has 30 rows of five coordinates. NumPy uses the same five values from `p_g` for every row of `self.X`.

I checked these shapes by printing them in Python


## 1.3 Classes (4 points)

(a) `f = Booth()` runs which `__init__` method(s), in what order? Which line sets `f.lower`?

61-66
class Booth(Objective):
    """f(x, y) = (x + 2y - 7)^2 + (2x + y - 5)^2, in two dimensions only.
    Box: -10 <= x, y <= 10. Minimum: f(1, 3) = 0."""

    def __init__(self):
        super().__init__(2, -10.0, 10.0, [1.0, 3.0], 0.0)
booth passes -10.0 so lower becomes -10.0

(b) Which method runs for each of: `f(X)`, `len(swarm)`, `print(swarm)`?

For f(X), Objective.__call__() method calls self.value(X), which runs the  formula.

def __len__(self):
        """len(swarm): the number of particles."""
        return len(self.X)
47-49

For print(swarm), Python uses object.__str__(), to Swarm.__repr__() because Swarm doesn't define its own __str__().


(c) `__repr__` is written once, in `Objective`. Why does `repr(Booth())` give `Booth(dim=2)`, not
`Objective(dim=2)`?

 def __repr__(self):
        return (f"{type(self).__name__}({self.f!r}, n_particles={len(self)}, "
                f"t={self.t}, best={self.best_value():.4g})")
51-54



(d) `Booth` has no `__call__` method. Run `Booth()([1, 2, 3])`. What happens, and which line of code
makes it happen?

value error 
35-38

## 1.4 Copies (3 points)

(a) In `Swarm.best`, delete `.copy()`. Then run:

```python
from pso import Swarm, Rastrigin
swarm = Swarm(Rastrigin(dim=2), seed=7)
x, value = swarm.run(10)
print(x, value)
swarm.run(40)
print(x, value)
```

What changes between the two prints, what does not, and why? Is the second print still true? Put
`.copy()` back.

The position x stayed at [1.15240555, -4.67003384], and the saved value stayed at 3.0436822189422443 between the two prints.

Without .copy(), x can share memory with a row of self.P, so later updates to that row could change x. In my experiment, the saved position did not change.


(b) An AI tool may tell you that the `.copy()` in `self.P = self.X.copy()` (in `__init__`) is needed,
or else the personal bests would move with the particles. Delete that `.copy()`, then run `pytest`
and `run_demo.py`. Does anything change? Explain why. (Hint: does `step` change the array `self.X` in
place, or make a new array?) Put `.copy()` back.

I temporarily removed .copy() from self.P = self.X.copy() in Swarm.__init__(). After removing it, I ran pytest and all 4 tests passed. I also ran python run_demo.py, which completed successfully. The best value at step 60 was 0.002005. After restoring .copy(), I ran the demonstration again and got the same result.Removing .copy() did not change the results because Swarm.step() updates positions using: python
self.X = np.clip(self.X + self.V, self.f.lower, self.f.upper)

This creates a new array self.X, rather than changing the original array in place. Therefore, self.P continues referencing the original positions instead of automatically moving with self.X.


## 1.5 Who calls whom (3 points)

Ask an AI tool for the call graph of one run of `run_demo.py`: which functions and methods call which
(including the dunder methods, and the methods of `Objective` and its subclasses). Paste its answer
here, exactly as it gave it. Then check every edge in the code. List the edges it got right, the ones
it missed, and the ones it made up, each with the line of code that shows it.


**1. Creating the objective function**

- `run_demo.py` calls `Rastrigin.__init__()`.
- `Rastrigin.__init__()` calls `Objective.__init__()` through `super().__init__()`.

**2. Creating the swarm**

- `run_demo.py` calls `Swarm.__init__()`.
- `Swarm.__init__()` calls `Objective.__call__()` through `f(self.X)`.
- `Objective.__call__()` calls `Rastrigin.value()` through `self.value(X)`.
- `Swarm.__init__()` also calls `Swarm.best_value()`.

**3. Running the optimizer**

- `run_demo.py` calls `Swarm.run()`.
- `Swarm.run()` repeatedly calls `Swarm.step()`.
- `Swarm.step()` calls `Swarm.inertia()`.
- `Swarm.step()` calls `Objective.__call__()` through `self.f(self.X)`.
- `Objective.__call__()` calls `Rastrigin.value()`.
- `Swarm.step()` calls `Swarm.best_value()` when updating history.
- `Swarm.run()` calls `Swarm.best()` before returning.
- `Swarm.best()` calls `Swarm.best_value()`.

**4. Printing the swarm**

- `print(swarm)` uses `Swarm.__repr__()` through Python's default string conversion.
- `Swarm.__repr__()` calls `Swarm.__len__()` through `len(self)`.
- `Swarm.__repr__()` also calls `Swarm.best_value()`.

**5. Plotting**

- `run_demo.py` calls `plot_function(ax, f)`.
- `run_demo.py` calls `plot_swarm(ax, swarm)`.
- `plot_function()` evaluates the objective function, which calls `Objective.__call__()` and then `Rastrigin.value()`.

**6. Final output**

- `run_demo.py` calls `Swarm.best()`.
- `Swarm.best()` calls `Swarm.best_value()`.
- The final title uses `Swarm.__repr__()` through `f"{swarm!r}"`.

The main optimization path is:

`run_demo.py → Swarm.run() → Swarm.step() → Objective.__call__() → Rastrigin.value()`.




## 1.6 When the AI was wrong (2 points)

Describe one place in Part 1 where an AI answer was wrong, vague, or misleading, and how you found
out. If you never caught it out, say so, quote the answer you checked most carefully, and say how you
checked it.


Edges the AI got right:

- `run_demo.py → Swarm.run()` — `run_demo.py:17`
- `Swarm.run() → Swarm.step()` — the `self.step()` call in `pso/swarm.py`
- `Swarm.step() → Swarm.inertia()` — the velocity update in `pso/swarm.py`
- `Swarm.step() → Objective.__call__()` — `values = self.f(self.X)`
- `Objective.__call__() → Rastrigin.value()` — `return self.value(X)` in `pso/functions.py`
- `Swarm.run() → Swarm.best()` — `return self.best()`
- `Swarm.best() → Swarm.best_value()` — the return statement in `Swarm.best()`
- `Swarm.__repr__() → Swarm.__len__()` — the `len(self)` expression

I verified the connections by reading the actual function calls in `run_demo.py`, `pso/swarm.py`, and `pso/functions.py`.

Connections the AI missed:

The AI did not identify that `plot_swarm()` calls `Swarm.best()` through `x, _ = swarm.best()` in `pso/plots.py`. That also leads to a call to `Swarm.best_value()`.

Connections the AI made up:

I did not identify any invented connections among the main project methods in the AI-generated call graph. I checked the listed connections against the actual function calls in the code.

## Part 2: a test that fails

Pick one of your Part 2 tests. Break the code on purpose (for example, remove the `np.clip` of the
positions in `step`), run `pytest`, and paste the failure here. Then undo the change. Which test
caught it, and what did its message tell you?

I intentionally introduced a bug in `pso/swarm.py` by changing:
```python
self.X = np.clip(self.X + self.V, self.f.lower, self.f.upper)
```
to:

```python
self.X = self.X + self.V
```
This removed the position clipping that normally keeps particles inside the allowed search boundaries

```text
tests\test_swarm.py:35: AssertionError
=================== short test summary info ===================
FAILED tests/test_swarm.py::test_in_bounds - assert np.False_
================ 1 failed, 4 passed in 26.01s =================
```


The `test_in_bounds` test caught the bug. Which i added 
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


The assertion failure showed that at least one boundary condition was violated. Because I removed position clipping, the failure indicates that a particle moved outside the permitted search interval.

This demonstrated that my test could detect an actual error in the optimizer.