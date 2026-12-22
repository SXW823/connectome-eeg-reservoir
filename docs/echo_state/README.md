# Do the tuned reservoirs forget their initial state?

`scripts/check_echo_state.py`, BCI IV 2a, 9 subjects, seeds 0 and 1, 6 subnets, 4 wirings (432 runs), 40 training trials each, at the hyperparameters
chosen by tuning. Two runs per reservoir: from zero (as in all experiments) and from a uniform random state in [-1, 1], a harsh test.
`dist_rel` is the distance between the two readout vectors relative to the distance between two different trials.

**Mostly no.** After one trial (3 s) only 6% of the reservoirs are below 0.1, after three trials in a row 22%. So the echo state property does not
hold in practice for most tuned reservoirs, in any wiring. Every trial starts from zero in all experiments, so results are deterministic and
comparable between wirings, but they depend on that reset. States stay bounded by construction (leaky tanh), and few saturate.

|                                          |   median effective spectral radius |   median dist_rel |   median dist_rel_x3 |   share with dist_rel_x3 < 0.1 |   median saturated |   max saturated |
|:-----------------------------------------|-----------------------------------:|------------------:|---------------------:|-------------------------------:|-------------------:|----------------:|
| ('central_complex', 'connectome')        |                              4.812 |             0.626 |                0.705 |                          0.148 |              0.019 |           0.267 |
| ('central_complex', 'degree_preserving') |                              1.56  |             0.487 |                0.359 |                          0.278 |              0.001 |           0.092 |
| ('central_complex', 'hops_short')        |                              4.303 |             0.465 |                0.505 |                          0.148 |              0.013 |           0.278 |
| ('central_complex', 'shuffled_weights')  |                              3.333 |             0.607 |                0.624 |                          0.037 |              0.007 |           0.237 |
| ('sensorimotor', 'connectome')           |                              1.802 |             1.6   |                0.702 |                          0.352 |              0     |           0.169 |
| ('sensorimotor', 'degree_preserving')    |                              1.184 |             1.117 |                0.64  |                          0.204 |              0     |           0.009 |
| ('sensorimotor', 'hops_short')           |                              1.813 |             1.347 |                0.473 |                          0.407 |              0     |           0.011 |
| ('sensorimotor', 'shuffled_weights')     |                              1.633 |             2.73  |                0.998 |                          0.204 |              0     |           0.04  |
