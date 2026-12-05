# Part 4: does a falling inertia weight help?

Your name:DeonnaShapley

## The results

Paste the table that `python compare.py` prints:

```
c:\Users\dcs355\Documents\pg1.png
```

The convergence of both swarms on the four functions:

(ece105) C:\Users\dcs355\Documents\Project_Code>
python compare.py
compare.py: Part 4 is not written yet
Function           Swarm                          Mean       Median          Std    Success
Sphere             Swarm                   6.07212e-10  2.82203e-10  9.10926e-10    100.00%
Sphere             LinearInertiaSwarm      3.53874e-14  5.38576e-15  5.20108e-14    100.00%
Rosenbrock         Swarm                       23.7678      5.65305      66.0584      0.00%
Rosenbrock         LinearInertiaSwarm          8.32904      5.93487      12.1746      0.00%
Rastrigin          Swarm                       7.24246      6.96524        3.208      0.00%
Rastrigin          LinearInertiaSwarm          8.11488      6.96514      3.33726      0.00%
Ackley             Swarm                   0.000225014  0.000169572  0.000152728     15.00%
Ackley             LinearInertiaSwarm         0.082316  1.70884e-06     0.358785     95.00%


![Convergence of Swarm and LinearInertiaSwarm](compare.png)

## Discussion (200 to 300 words)

Your interpretation of your numbers, in your own words: an AI tool may criticize your draft, but it
may not write it. Answer these questions:

Based on my results, LinearInertiaSwarm performed better on some functions, but regular Swarm performed better on others. For Sphere, LinearInertiaSwarm had a lower mean and median. On Rastrigin, regular Swarm had a lower mean, while the medians were almost identical. Rosenbrock showed mixed results, and LinearInertiaSwarm had a better median and success rate on Ackley. The mean, median, and success rate did not always agree because they measure different things. The mean shows the average result, while the median shows the middle result. Looking at Ackley, seed 8 had a much worse result than the other runs. This increased the mean even though most runs were successful. I think the median gives a better idea of a typical run, while the mean helps identify the effect of unusually poor results.
Looking at my convergence graphs, I noticed that on Sphere and Ackley, regular Swarm initially improved faster, but LinearInertiaSwarm overtook it later. On Rosenbrock and Rastrigin, most of the improvement happened early, followed by slower progress. LinearInertiaSwarm starts with higher inertia, allowing more exploration, and gradually decreases its inertia to help refine its results.
I think 20 runs provide useful information, but more runs would give a better picture. One poor run can skew the overall average. Running 100 or 200 trials would show how consistently each optimizer performs and whether the results remain similar.ia. The mean, median, and success rate did not always agree because the are just genneraly producing diffrent quantity. if you look at each individuilly such ad mean you get a better idea of the teasts overall run. specificly looking at the mean helps to see where the biggest jumps are. Looking at my convergence graphs, I noticed that On Sphere and Ackley, regular Swarm initially improved faster, but LinearInertiaSwarm overtook it later. On Rosenbrock and Rastrigin, much of the improvement happened early, followed by slower progress. since LinearInertiaSwarm has the ability to move back and forth in its inerta seeting it was able to have a larger data base in its collection while still remaining persise. I think 20 runs provide useful information, but more runs would give a better picture. if ou haveone poor run mixed in it could sckew your overall result. as well as being able to see a greater range would allow you to see how consistitinly the code makes ciertian leaps. 

1. On which functions does `LinearInertiaSwarm` end closer to the minimum than `Swarm`? On which is
   it no better, or worse?

   LinearInertiaSwarm is clearly better on Sphere by mean and median; Ackley favors it by median and success rate. Rosenbrock and Rastrigin have mixed results.


2. Do the mean, the median, and the success rate tell the same story? Where they disagree, find the
   runs that cause it (look at the final gaps, seed by seed), and say which number you trust and why.

   No. Ackley seed 8 explains the unusually high mean for LinearInertiaSwarm.


3. In the plot, when does each swarm make most of its progress? Connect that to the inertia weight:
   0.729 at every step for `Swarm`, and 0.9 falling to 0.4 for `LinearInertiaSwarm`.

   Swarm often improves faster initially; LinearInertiaSwarm catches up or overtakes it later on Sphere and Ackley.


4. Is 20 runs enough to be sure? What experiment would make you more confident?

A mixed or negative result, reported honestly and explained, earns full credit.


Twenty runs provide useful evidence, but more seeds would help assess how consistently the results hold.
