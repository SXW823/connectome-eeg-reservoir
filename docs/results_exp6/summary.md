# Experiment 6

Few-shot: 9 subjects, trials per class [np.int64(5), np.int64(10), np.int64(20), np.int64(40), np.int64(72)], 20 resamples per size (1 at the full size).

## Mean test accuracy (session 1), by trials per class

|                                                                |     5 |    10 |      20 |      40 |    72 |
|:---------------------------------------------------------------|------:|------:|--------:|--------:|------:|
| ('central_complex_1000', 'csp', 'connectome')                  | 0.39  | 0.435 |   0.475 |   0.517 | 0.547 |
| ('central_complex_1000', 'csp', 'csp_lda')                     | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('central_complex_1000', 'csp', 'degree_preserving')           | 0.448 | 0.501 |   0.544 |   0.58  | 0.607 |
| ('central_complex_1000', 'csp', 'eegnet')                      | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('central_complex_1000', 'csp', 'erdos_renyi')                 | 0.461 | 0.514 |   0.559 |   0.592 | 0.619 |
| ('central_complex_1000', 'csp', 'no_recurrence')               | 0.386 | 0.43  |   0.461 |   0.484 | 0.504 |
| ('central_complex_1000', 'csp', 'reciprocity_preserving')      | 0.449 | 0.496 |   0.538 |   0.57  | 0.605 |
| ('central_complex_1000', 'csp', 'shuffled_weights')            | 0.41  | 0.466 |   0.514 |   0.557 | 0.589 |
| ('central_complex_1000', 'envelope', 'connectome')             | 0.305 | 0.319 |   0.341 |   0.366 | 0.387 |
| ('central_complex_1000', 'envelope', 'csp_lda')                | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('central_complex_1000', 'envelope', 'degree_preserving')      | 0.34  | 0.355 |   0.386 |   0.409 | 0.432 |
| ('central_complex_1000', 'envelope', 'eegnet')                 | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('central_complex_1000', 'envelope', 'erdos_renyi')            | 0.347 | 0.364 |   0.392 |   0.412 | 0.435 |
| ('central_complex_1000', 'envelope', 'no_recurrence')          | 0.302 | 0.313 |   0.334 |   0.357 | 0.375 |
| ('central_complex_1000', 'envelope', 'reciprocity_preserving') | 0.341 | 0.357 |   0.38  |   0.404 | 0.424 |
| ('central_complex_1000', 'envelope', 'shuffled_weights')       | 0.3   | 0.315 |   0.35  |   0.381 | 0.408 |
| ('mushroom_body_1000', 'csp', 'connectome')                    | 0.412 | 0.453 |   0.492 |   0.525 | 0.549 |
| ('mushroom_body_1000', 'csp', 'csp_lda')                       | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('mushroom_body_1000', 'csp', 'degree_preserving')             | 0.403 | 0.452 |   0.484 |   0.519 | 0.548 |
| ('mushroom_body_1000', 'csp', 'eegnet')                        | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('mushroom_body_1000', 'csp', 'erdos_renyi')                   | 0.389 | 0.451 |   0.505 |   0.54  | 0.569 |
| ('mushroom_body_1000', 'csp', 'no_recurrence')                 | 0.388 | 0.432 |   0.465 |   0.489 | 0.508 |
| ('mushroom_body_1000', 'csp', 'reciprocity_preserving')        | 0.404 | 0.449 |   0.487 |   0.521 | 0.542 |
| ('mushroom_body_1000', 'csp', 'shuffled_weights')              | 0.4   | 0.45  |   0.484 |   0.52  | 0.549 |
| ('mushroom_body_1000', 'envelope', 'connectome')               | 0.309 | 0.323 |   0.349 |   0.38  | 0.404 |
| ('mushroom_body_1000', 'envelope', 'csp_lda')                  | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('mushroom_body_1000', 'envelope', 'degree_preserving')        | 0.321 | 0.335 |   0.355 |   0.381 | 0.404 |
| ('mushroom_body_1000', 'envelope', 'eegnet')                   | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('mushroom_body_1000', 'envelope', 'erdos_renyi')              | 0.264 | 0.27  |   0.293 |   0.323 | 0.353 |
| ('mushroom_body_1000', 'envelope', 'no_recurrence')            | 0.302 | 0.315 |   0.334 |   0.362 | 0.383 |
| ('mushroom_body_1000', 'envelope', 'reciprocity_preserving')   | 0.317 | 0.333 |   0.353 |   0.38  | 0.394 |
| ('mushroom_body_1000', 'envelope', 'shuffled_weights')         | 0.3   | 0.316 |   0.343 |   0.373 | 0.398 |
| ('sensorimotor_1000', 'csp', 'connectome')                     | 0.389 | 0.429 |   0.478 |   0.527 | 0.563 |
| ('sensorimotor_1000', 'csp', 'csp_lda')                        | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('sensorimotor_1000', 'csp', 'degree_preserving')              | 0.455 | 0.507 |   0.554 |   0.593 | 0.619 |
| ('sensorimotor_1000', 'csp', 'eegnet')                         | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('sensorimotor_1000', 'csp', 'erdos_renyi')                    | 0.465 | 0.517 |   0.561 |   0.599 | 0.617 |
| ('sensorimotor_1000', 'csp', 'no_recurrence')                  | 0.25  | 0.25  |   0.25  |   0.25  | 0.25  |
| ('sensorimotor_1000', 'csp', 'reciprocity_preserving')         | 0.459 | 0.507 |   0.553 |   0.593 | 0.623 |
| ('sensorimotor_1000', 'csp', 'shuffled_weights')               | 0.417 | 0.463 |   0.508 |   0.545 | 0.572 |
| ('sensorimotor_1000', 'envelope', 'connectome')                | 0.318 | 0.333 |   0.347 |   0.365 | 0.393 |
| ('sensorimotor_1000', 'envelope', 'csp_lda')                   | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('sensorimotor_1000', 'envelope', 'degree_preserving')         | 0.342 | 0.362 |   0.389 |   0.416 | 0.447 |
| ('sensorimotor_1000', 'envelope', 'eegnet')                    | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('sensorimotor_1000', 'envelope', 'erdos_renyi')               | 0.349 | 0.366 |   0.396 |   0.421 | 0.441 |
| ('sensorimotor_1000', 'envelope', 'no_recurrence')             | 0.25  | 0.25  |   0.25  |   0.25  | 0.25  |
| ('sensorimotor_1000', 'envelope', 'reciprocity_preserving')    | 0.333 | 0.354 |   0.385 |   0.415 | 0.444 |
| ('sensorimotor_1000', 'envelope', 'shuffled_weights')          | 0.324 | 0.345 |   0.368 |   0.392 | 0.412 |
| ('sensorimotor_2000', 'csp', 'connectome')                     | 0.411 | 0.456 |   0.509 |   0.561 | 0.598 |
| ('sensorimotor_2000', 'csp', 'csp_lda')                        | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('sensorimotor_2000', 'csp', 'degree_preserving')              | 0.466 | 0.519 |   0.563 |   0.6   | 0.623 |
| ('sensorimotor_2000', 'csp', 'eegnet')                         | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('sensorimotor_2000', 'csp', 'erdos_renyi')                    | 0.471 | 0.525 |   0.568 |   0.602 | 0.626 |
| ('sensorimotor_2000', 'csp', 'no_recurrence')                  | 0.25  | 0.25  |   0.25  |   0.25  | 0.25  |
| ('sensorimotor_2000', 'csp', 'reciprocity_preserving')         | 0.456 | 0.509 |   0.558 |   0.597 | 0.619 |
| ('sensorimotor_2000', 'csp', 'shuffled_weights')               | 0.423 | 0.477 |   0.527 |   0.575 | 0.599 |
| ('sensorimotor_2000', 'envelope', 'connectome')                | 0.319 | 0.333 |   0.357 |   0.385 | 0.414 |
| ('sensorimotor_2000', 'envelope', 'csp_lda')                   | 0.439 | 0.511 |   0.554 |   0.585 | 0.611 |
| ('sensorimotor_2000', 'envelope', 'degree_preserving')         | 0.349 | 0.37  |   0.4   |   0.425 | 0.456 |
| ('sensorimotor_2000', 'envelope', 'eegnet')                    | 0.34  | 0.381 | nan     | nan     | 0.611 |
| ('sensorimotor_2000', 'envelope', 'erdos_renyi')               | 0.351 | 0.367 |   0.403 |   0.424 | 0.453 |
| ('sensorimotor_2000', 'envelope', 'no_recurrence')             | 0.25  | 0.25  |   0.25  |   0.25  | 0.25  |
| ('sensorimotor_2000', 'envelope', 'reciprocity_preserving')    | 0.337 | 0.358 |   0.389 |   0.42  | 0.452 |
| ('sensorimotor_2000', 'envelope', 'shuffled_weights')          | 0.306 | 0.334 |   0.365 |   0.395 | 0.425 |

## Leave-one-subject-out: mean accuracy by target calibration trials per class

|                                                    |     0 |     5 |    10 |
|:---------------------------------------------------|------:|------:|------:|
| ('central_complex_1000', 'connectome')             | 0.466 | 0.476 | 0.484 |
| ('central_complex_1000', 'csp_lda')                | 0.522 | 0.526 | 0.528 |
| ('central_complex_1000', 'degree_preserving')      | 0.49  | 0.502 | 0.509 |
| ('central_complex_1000', 'erdos_renyi')            | 0.503 | 0.513 | 0.52  |
| ('central_complex_1000', 'no_recurrence')          | 0.398 | 0.403 | 0.405 |
| ('central_complex_1000', 'reciprocity_preserving') | 0.491 | 0.499 | 0.504 |
| ('central_complex_1000', 'shuffled_weights')       | 0.492 | 0.499 | 0.505 |
| ('mushroom_body_1000', 'connectome')               | 0.451 | 0.459 | 0.462 |
| ('mushroom_body_1000', 'csp_lda')                  | 0.522 | 0.526 | 0.528 |
| ('mushroom_body_1000', 'degree_preserving')        | 0.456 | 0.462 | 0.464 |
| ('mushroom_body_1000', 'erdos_renyi')              | 0.468 | 0.475 | 0.48  |
| ('mushroom_body_1000', 'no_recurrence')            | 0.398 | 0.402 | 0.405 |
| ('mushroom_body_1000', 'reciprocity_preserving')   | 0.45  | 0.457 | 0.46  |
| ('mushroom_body_1000', 'shuffled_weights')         | 0.452 | 0.46  | 0.464 |
| ('sensorimotor_1000', 'connectome')                | 0.479 | 0.487 | 0.491 |
| ('sensorimotor_1000', 'csp_lda')                   | 0.522 | 0.526 | 0.528 |
| ('sensorimotor_1000', 'degree_preserving')         | 0.502 | 0.512 | 0.521 |
| ('sensorimotor_1000', 'erdos_renyi')               | 0.5   | 0.51  | 0.52  |
| ('sensorimotor_1000', 'no_recurrence')             | 0.25  | 0.25  | 0.25  |
| ('sensorimotor_1000', 'reciprocity_preserving')    | 0.494 | 0.506 | 0.514 |
| ('sensorimotor_1000', 'shuffled_weights')          | 0.497 | 0.504 | 0.503 |

## Pre-registered comparisons (area under the learning curve, Holm over the two primary nulls)

| subnet               | input    | measure   | n_per_class   | comparison                          |   mean_diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:---------------------|:---------|:----------|:--------------|:------------------------------------|------------:|--------:|--------:|-------:|----:|-------:|---------:|
| central_complex_1000 | csp      | aulc      | all           | connectome - degree_preserving      |     -0.0634 | -0.0854 | -0.0403 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | aulc      | all           | connectome - reciprocity_preserving |     -0.0592 | -0.0788 | -0.0387 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | aulc      | all           | connectome - shuffled_weights       |     -0.0346 | -0.0471 | -0.0219 |      0 |   9 | 0.0039 | nan      |
| central_complex_1000 | csp      | aulc      | all           | connectome - erdos_renyi            |     -0.0761 | -0.1014 | -0.0497 |      0 |   9 | 0.0039 | nan      |
| central_complex_1000 | envelope | aulc      | all           | connectome - degree_preserving      |     -0.0409 | -0.0611 | -0.0216 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | envelope | aulc      | all           | connectome - reciprocity_preserving |     -0.0378 | -0.059  | -0.0174 |      1 |   9 | 0.0195 |   0.0195 |
| central_complex_1000 | envelope | aulc      | all           | connectome - shuffled_weights       |     -0.0073 | -0.0177 |  0.0022 |      2 |   9 | 0.2031 | nan      |
| central_complex_1000 | envelope | aulc      | all           | connectome - erdos_renyi            |     -0.0467 | -0.0719 | -0.0225 |      2 |   9 | 0.0195 | nan      |
| mushroom_body_1000   | csp      | aulc      | all           | connectome - degree_preserving      |      0.0052 | -0.0007 |  0.0107 |      6 |   9 | 0.1641 |   0.3281 |
| mushroom_body_1000   | csp      | aulc      | all           | connectome - reciprocity_preserving |      0.0055 | -0.0015 |  0.0114 |      7 |   9 | 0.2031 |   0.3281 |
| mushroom_body_1000   | csp      | aulc      | all           | connectome - shuffled_weights       |      0.0057 |  0.0026 |  0.009  |      8 |   9 | 0.0117 | nan      |
| mushroom_body_1000   | csp      | aulc      | all           | connectome - erdos_renyi            |     -0.0045 | -0.0253 |  0.014  |      5 |   9 | 1      | nan      |
| mushroom_body_1000   | envelope | aulc      | all           | connectome - degree_preserving      |     -0.0062 | -0.0129 |  0.0015 |      2 |   9 | 0.1289 |   0.2578 |
| mushroom_body_1000   | envelope | aulc      | all           | connectome - reciprocity_preserving |     -0.0024 | -0.0101 |  0.0058 |      4 |   9 | 0.6523 |   0.6523 |
| mushroom_body_1000   | envelope | aulc      | all           | connectome - shuffled_weights       |      0.007  |  0.0012 |  0.0138 |      7 |   9 | 0.0742 | nan      |
| mushroom_body_1000   | envelope | aulc      | all           | connectome - erdos_renyi            |      0.0524 |  0.0346 |  0.0686 |      9 |   9 | 0.0039 | nan      |
| sensorimotor_1000    | csp      | aulc      | all           | connectome - degree_preserving      |     -0.0684 | -0.0837 | -0.0528 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | aulc      | all           | connectome - reciprocity_preserving |     -0.0697 | -0.0854 | -0.054  |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | aulc      | all           | connectome - shuffled_weights       |     -0.0239 | -0.0303 | -0.0174 |      0 |   9 | 0.0039 | nan      |
| sensorimotor_1000    | csp      | aulc      | all           | connectome - erdos_renyi            |     -0.0744 | -0.0923 | -0.0567 |      0 |   9 | 0.0039 | nan      |
| sensorimotor_1000    | envelope | aulc      | all           | connectome - degree_preserving      |     -0.0398 | -0.054  | -0.0245 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | envelope | aulc      | all           | connectome - reciprocity_preserving |     -0.0346 | -0.0481 | -0.0214 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | envelope | aulc      | all           | connectome - shuffled_weights       |     -0.0168 | -0.0283 | -0.006  |      2 |   9 | 0.0391 | nan      |
| sensorimotor_1000    | envelope | aulc      | all           | connectome - erdos_renyi            |     -0.0434 | -0.0591 | -0.0262 |      1 |   9 | 0.0078 | nan      |
| sensorimotor_2000    | csp      | aulc      | all           | connectome - degree_preserving      |     -0.0474 | -0.0591 | -0.0362 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | aulc      | all           | connectome - reciprocity_preserving |     -0.0408 | -0.0511 | -0.0299 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | aulc      | all           | connectome - shuffled_weights       |     -0.0132 | -0.0192 | -0.0078 |      0 |   9 | 0.0039 | nan      |
| sensorimotor_2000    | csp      | aulc      | all           | connectome - erdos_renyi            |     -0.0515 | -0.0631 | -0.0389 |      0 |   9 | 0.0039 | nan      |
| sensorimotor_2000    | envelope | aulc      | all           | connectome - degree_preserving      |     -0.0385 | -0.0517 | -0.0247 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | aulc      | all           | connectome - reciprocity_preserving |     -0.0297 | -0.0423 | -0.0173 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | aulc      | all           | connectome - shuffled_weights       |     -0.0034 | -0.0076 |  0.0008 |      3 |   9 | 0.1641 | nan      |
| sensorimotor_2000    | envelope | aulc      | all           | connectome - erdos_renyi            |     -0.0381 | -0.0515 | -0.0235 |      0 |   9 | 0.0039 | nan      |

## Connectome minus primary nulls at each training size

| subnet               | input    | measure   |   n_per_class | comparison                          |   mean_diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:---------------------|:---------|:----------|--------------:|:------------------------------------|------------:|--------:|--------:|-------:|----:|-------:|---------:|
| central_complex_1000 | csp      | acc       |             5 | connectome - degree_preserving      |     -0.0574 | -0.0864 | -0.0297 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |             5 | connectome - reciprocity_preserving |     -0.059  | -0.0883 | -0.0317 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            10 | connectome - degree_preserving      |     -0.0664 | -0.0915 | -0.0405 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            10 | connectome - reciprocity_preserving |     -0.0609 | -0.0809 | -0.0399 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            20 | connectome - degree_preserving      |     -0.0695 | -0.0937 | -0.0445 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            20 | connectome - reciprocity_preserving |     -0.0637 | -0.0851 | -0.0416 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            40 | connectome - degree_preserving      |     -0.0636 | -0.0883 | -0.0401 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            40 | connectome - reciprocity_preserving |     -0.0537 | -0.074  | -0.0335 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp      | acc       |            72 | connectome - degree_preserving      |     -0.0602 | -0.0867 | -0.0344 |      1 |   9 | 0.0078 |   0.0078 |
| central_complex_1000 | csp      | acc       |            72 | connectome - reciprocity_preserving |     -0.0586 | -0.0784 | -0.0386 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | envelope | acc       |             5 | connectome - degree_preserving      |     -0.0343 | -0.0609 | -0.0129 |      1 |   9 | 0.0078 |   0.0078 |
| central_complex_1000 | envelope | acc       |             5 | connectome - reciprocity_preserving |     -0.0362 | -0.0613 | -0.0154 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | envelope | acc       |            10 | connectome - degree_preserving      |     -0.0367 | -0.0601 | -0.0156 |      1 |   9 | 0.0117 |   0.0234 |
| central_complex_1000 | envelope | acc       |            10 | connectome - reciprocity_preserving |     -0.0384 | -0.0621 | -0.0167 |      2 |   9 | 0.0273 |   0.0273 |
| central_complex_1000 | envelope | acc       |            20 | connectome - degree_preserving      |     -0.0452 | -0.0679 | -0.0238 |      1 |   9 | 0.0078 |   0.0156 |
| central_complex_1000 | envelope | acc       |            20 | connectome - reciprocity_preserving |     -0.0391 | -0.0617 | -0.0181 |      1 |   9 | 0.0117 |   0.0156 |
| central_complex_1000 | envelope | acc       |            40 | connectome - degree_preserving      |     -0.0435 | -0.0608 | -0.0259 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | envelope | acc       |            40 | connectome - reciprocity_preserving |     -0.0389 | -0.057  | -0.019  |      1 |   9 | 0.0117 |   0.0117 |
| central_complex_1000 | envelope | acc       |            72 | connectome - degree_preserving      |     -0.0448 | -0.0624 | -0.0264 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | envelope | acc       |            72 | connectome - reciprocity_preserving |     -0.0367 | -0.0576 | -0.0142 |      1 |   9 | 0.0195 |   0.0195 |
| mushroom_body_1000   | csp      | acc       |             5 | connectome - degree_preserving      |      0.0088 |  0.0024 |  0.016  |      7 |   9 | 0.0352 |   0.0703 |
| mushroom_body_1000   | csp      | acc       |             5 | connectome - reciprocity_preserving |      0.0081 |  0.0025 |  0.0138 |      6 |   9 | 0.0547 |   0.0703 |
| mushroom_body_1000   | csp      | acc       |            10 | connectome - degree_preserving      |      0.0014 | -0.005  |  0.0079 |      5 |   9 | 1      |   1      |
| mushroom_body_1000   | csp      | acc       |            10 | connectome - reciprocity_preserving |      0.0045 | -0.0042 |  0.0136 |      5 |   9 | 0.5703 |   1      |
| mushroom_body_1000   | csp      | acc       |            20 | connectome - degree_preserving      |      0.0077 | -0.0028 |  0.0176 |      7 |   9 | 0.2031 |   0.4062 |
| mushroom_body_1000   | csp      | acc       |            20 | connectome - reciprocity_preserving |      0.0042 | -0.0052 |  0.0131 |      6 |   9 | 0.25   |   0.4062 |
| mushroom_body_1000   | csp      | acc       |            40 | connectome - degree_preserving      |      0.0061 | -0.0007 |  0.0124 |      6 |   9 | 0.1289 |   0.2578 |
| mushroom_body_1000   | csp      | acc       |            40 | connectome - reciprocity_preserving |      0.0035 | -0.0038 |  0.0094 |      6 |   9 | 0.3008 |   0.3008 |
| mushroom_body_1000   | csp      | acc       |            72 | connectome - degree_preserving      |      0.0019 | -0.0071 |  0.0123 |      4 |   9 | 0.9766 |   0.9766 |
| mushroom_body_1000   | csp      | acc       |            72 | connectome - reciprocity_preserving |      0.007  | -0.0052 |  0.0181 |      7 |   9 | 0.1641 |   0.3281 |
| mushroom_body_1000   | envelope | acc       |             5 | connectome - degree_preserving      |     -0.0118 | -0.0165 | -0.0072 |      0 |   9 | 0.0039 |   0.0078 |
| mushroom_body_1000   | envelope | acc       |             5 | connectome - reciprocity_preserving |     -0.0074 | -0.0143 | -0.0008 |      3 |   9 | 0.1289 |   0.1289 |
| mushroom_body_1000   | envelope | acc       |            10 | connectome - degree_preserving      |     -0.0121 | -0.0204 | -0.0045 |      1 |   9 | 0.0312 |   0.0312 |
| mushroom_body_1000   | envelope | acc       |            10 | connectome - reciprocity_preserving |     -0.0103 | -0.0196 | -0.0037 |      1 |   9 | 0.0117 |   0.0234 |
| mushroom_body_1000   | envelope | acc       |            20 | connectome - degree_preserving      |     -0.0054 | -0.0144 |  0.0044 |      2 |   9 | 0.3008 |   0.6016 |
| mushroom_body_1000   | envelope | acc       |            20 | connectome - reciprocity_preserving |     -0.0041 | -0.0175 |  0.0104 |      4 |   9 | 0.4258 |   0.6016 |
| mushroom_body_1000   | envelope | acc       |            40 | connectome - degree_preserving      |     -0.0019 | -0.0104 |  0.0101 |      3 |   9 | 0.25   |   0.5    |
| mushroom_body_1000   | envelope | acc       |            40 | connectome - reciprocity_preserving |     -0.0005 | -0.0111 |  0.0115 |      4 |   9 | 0.7344 |   0.7344 |
| mushroom_body_1000   | envelope | acc       |            72 | connectome - degree_preserving      |      0.0001 | -0.0111 |  0.0115 |      4 |   9 | 0.9297 |   0.9297 |
| mushroom_body_1000   | envelope | acc       |            72 | connectome - reciprocity_preserving |      0.0101 |  0.0017 |  0.0192 |      7 |   9 | 0.0742 |   0.1484 |
| sensorimotor_1000    | csp      | acc       |             5 | connectome - degree_preserving      |     -0.0658 | -0.0861 | -0.0447 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |             5 | connectome - reciprocity_preserving |     -0.0703 | -0.0914 | -0.0476 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            10 | connectome - degree_preserving      |     -0.0781 | -0.0974 | -0.0571 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            10 | connectome - reciprocity_preserving |     -0.0781 | -0.0983 | -0.0549 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            20 | connectome - degree_preserving      |     -0.0761 | -0.092  | -0.0591 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            20 | connectome - reciprocity_preserving |     -0.0743 | -0.0913 | -0.0571 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            40 | connectome - degree_preserving      |     -0.0664 | -0.0863 | -0.049  |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            40 | connectome - reciprocity_preserving |     -0.0662 | -0.0856 | -0.0485 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            72 | connectome - degree_preserving      |     -0.0555 | -0.0746 | -0.0376 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp      | acc       |            72 | connectome - reciprocity_preserving |     -0.0596 | -0.0794 | -0.0417 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | envelope | acc       |             5 | connectome - degree_preserving      |     -0.024  | -0.0364 | -0.0116 |      2 |   9 | 0.0195 |   0.0234 |
| sensorimotor_1000    | envelope | acc       |             5 | connectome - reciprocity_preserving |     -0.0144 | -0.0268 | -0.0048 |      1 |   9 | 0.0117 |   0.0234 |
| sensorimotor_1000    | envelope | acc       |            10 | connectome - degree_preserving      |     -0.029  | -0.0434 | -0.0134 |      2 |   9 | 0.0195 |   0.0234 |
| sensorimotor_1000    | envelope | acc       |            10 | connectome - reciprocity_preserving |     -0.0209 | -0.0315 | -0.0101 |      1 |   9 | 0.0117 |   0.0234 |
| sensorimotor_1000    | envelope | acc       |            20 | connectome - degree_preserving      |     -0.042  | -0.0607 | -0.021  |      1 |   9 | 0.0117 |   0.0156 |
| sensorimotor_1000    | envelope | acc       |            20 | connectome - reciprocity_preserving |     -0.0384 | -0.0551 | -0.0209 |      1 |   9 | 0.0078 |   0.0156 |
| sensorimotor_1000    | envelope | acc       |            40 | connectome - degree_preserving      |     -0.0506 | -0.0702 | -0.0302 |      1 |   9 | 0.0078 |   0.0156 |
| sensorimotor_1000    | envelope | acc       |            40 | connectome - reciprocity_preserving |     -0.0492 | -0.0688 | -0.0292 |      1 |   9 | 0.0078 |   0.0156 |
| sensorimotor_1000    | envelope | acc       |            72 | connectome - degree_preserving      |     -0.0535 | -0.0664 | -0.0409 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | envelope | acc       |            72 | connectome - reciprocity_preserving |     -0.0504 | -0.0675 | -0.0364 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |             5 | connectome - degree_preserving      |     -0.055  | -0.0698 | -0.0388 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |             5 | connectome - reciprocity_preserving |     -0.0447 | -0.0573 | -0.0306 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            10 | connectome - degree_preserving      |     -0.0635 | -0.0823 | -0.0483 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            10 | connectome - reciprocity_preserving |     -0.053  | -0.0684 | -0.0382 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            20 | connectome - degree_preserving      |     -0.0539 | -0.0683 | -0.0399 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            20 | connectome - reciprocity_preserving |     -0.0493 | -0.0645 | -0.0349 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            40 | connectome - degree_preserving      |     -0.0392 | -0.0509 | -0.0292 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            40 | connectome - reciprocity_preserving |     -0.0357 | -0.0467 | -0.0254 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | csp      | acc       |            72 | connectome - degree_preserving      |     -0.0253 | -0.0385 | -0.0112 |      1 |   9 | 0.0117 |   0.0234 |
| sensorimotor_2000    | csp      | acc       |            72 | connectome - reciprocity_preserving |     -0.0214 | -0.0336 | -0.0075 |      1 |   9 | 0.0273 |   0.0273 |
| sensorimotor_2000    | envelope | acc       |             5 | connectome - degree_preserving      |     -0.0298 | -0.0417 | -0.0176 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |             5 | connectome - reciprocity_preserving |     -0.018  | -0.0302 | -0.0048 |      2 |   9 | 0.0391 |   0.0391 |
| sensorimotor_2000    | envelope | acc       |            10 | connectome - degree_preserving      |     -0.0367 | -0.0514 | -0.02   |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |            10 | connectome - reciprocity_preserving |     -0.0243 | -0.0387 | -0.0101 |      2 |   9 | 0.0195 |   0.0195 |
| sensorimotor_2000    | envelope | acc       |            20 | connectome - degree_preserving      |     -0.043  | -0.0617 | -0.0234 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |            20 | connectome - reciprocity_preserving |     -0.0328 | -0.0499 | -0.0157 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |            40 | connectome - degree_preserving      |     -0.0408 | -0.0568 | -0.0255 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |            40 | connectome - reciprocity_preserving |     -0.0351 | -0.0491 | -0.0225 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |            72 | connectome - degree_preserving      |     -0.0422 | -0.0581 | -0.0289 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_2000    | envelope | acc       |            72 | connectome - reciprocity_preserving |     -0.0382 | -0.0537 | -0.0241 |      0 |   9 | 0.0039 |   0.0078 |

## Reservoir minus CSP+LDA (F3, descriptive)

| subnet               | input    | measure   |   n_per_class | comparison                  |   mean_diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:---------------------|:---------|:----------|--------------:|:----------------------------|------------:|--------:|--------:|-------:|----:|-------:|---------:|
| central_complex_1000 | csp      | acc       |             5 | connectome - csp_lda        |     -0.0486 | -0.0772 | -0.024  |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | csp      | acc       |             5 | degree_preserving - csp_lda |      0.0087 | -0.0045 |  0.0237 |      5 |   9 | 0.5703 |      nan |
| central_complex_1000 | csp      | acc       |            10 | connectome - csp_lda        |     -0.076  | -0.1053 | -0.0459 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | csp      | acc       |            10 | degree_preserving - csp_lda |     -0.0095 | -0.0226 |  0.0023 |      3 |   9 | 0.2031 |      nan |
| central_complex_1000 | csp      | acc       |            20 | connectome - csp_lda        |     -0.0789 | -0.1132 | -0.0442 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | csp      | acc       |            20 | degree_preserving - csp_lda |     -0.0094 | -0.0212 |  0.0033 |      3 |   9 | 0.25   |      nan |
| central_complex_1000 | csp      | acc       |            40 | connectome - csp_lda        |     -0.0686 | -0.1036 | -0.036  |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | csp      | acc       |            40 | degree_preserving - csp_lda |     -0.005  | -0.028  |  0.0128 |      5 |   9 | 0.7344 |      nan |
| central_complex_1000 | csp      | acc       |            72 | connectome - csp_lda        |     -0.0641 | -0.0985 | -0.0312 |      1 |   9 | 0.0078 |      nan |
| central_complex_1000 | csp      | acc       |            72 | degree_preserving - csp_lda |     -0.0039 | -0.0241 |  0.014  |      4 |   9 | 0.9102 |      nan |
| central_complex_1000 | envelope | acc       |             5 | connectome - csp_lda        |     -0.1337 | -0.1811 | -0.0834 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |             5 | degree_preserving - csp_lda |     -0.0994 | -0.1325 | -0.0635 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            10 | connectome - csp_lda        |     -0.1924 | -0.2527 | -0.127  |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            10 | degree_preserving - csp_lda |     -0.1557 | -0.2055 | -0.1033 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            20 | connectome - csp_lda        |     -0.2126 | -0.2777 | -0.1414 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            20 | degree_preserving - csp_lda |     -0.1675 | -0.2208 | -0.1116 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            40 | connectome - csp_lda        |     -0.2197 | -0.2777 | -0.1593 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            40 | degree_preserving - csp_lda |     -0.1763 | -0.2284 | -0.1256 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            72 | connectome - csp_lda        |     -0.2237 | -0.2772 | -0.1711 |      0 |   9 | 0.0039 |      nan |
| central_complex_1000 | envelope | acc       |            72 | degree_preserving - csp_lda |     -0.1789 | -0.2258 | -0.1366 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |             5 | connectome - csp_lda        |     -0.027  | -0.0422 | -0.0128 |      1 |   9 | 0.0117 |      nan |
| mushroom_body_1000   | csp      | acc       |             5 | degree_preserving - csp_lda |     -0.0358 | -0.0544 | -0.0177 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            10 | connectome - csp_lda        |     -0.0575 | -0.0791 | -0.0348 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            10 | degree_preserving - csp_lda |     -0.059  | -0.0819 | -0.0354 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            20 | connectome - csp_lda        |     -0.0621 | -0.0893 | -0.0348 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            20 | degree_preserving - csp_lda |     -0.0698 | -0.1003 | -0.0401 |      0 |   9 | 0.0078 |      nan |
| mushroom_body_1000   | csp      | acc       |            40 | connectome - csp_lda        |     -0.0604 | -0.0933 | -0.0316 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            40 | degree_preserving - csp_lda |     -0.0665 | -0.1044 | -0.0334 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            72 | connectome - csp_lda        |     -0.0613 | -0.0982 | -0.031  |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | csp      | acc       |            72 | degree_preserving - csp_lda |     -0.0632 | -0.1005 | -0.0297 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |             5 | connectome - csp_lda        |     -0.1295 | -0.1731 | -0.0833 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |             5 | degree_preserving - csp_lda |     -0.1177 | -0.1604 | -0.0719 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            10 | connectome - csp_lda        |     -0.188  | -0.2432 | -0.1274 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            10 | degree_preserving - csp_lda |     -0.1759 | -0.2315 | -0.116  |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            20 | connectome - csp_lda        |     -0.2043 | -0.261  | -0.1409 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            20 | degree_preserving - csp_lda |     -0.199  | -0.2586 | -0.1331 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            40 | connectome - csp_lda        |     -0.2057 | -0.2598 | -0.1516 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            40 | degree_preserving - csp_lda |     -0.2038 | -0.2628 | -0.1437 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            72 | connectome - csp_lda        |     -0.2063 | -0.2569 | -0.1597 |      0 |   9 | 0.0039 |      nan |
| mushroom_body_1000   | envelope | acc       |            72 | degree_preserving - csp_lda |     -0.2064 | -0.2605 | -0.1552 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | csp      | acc       |             5 | connectome - csp_lda        |     -0.05   | -0.0626 | -0.0364 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | csp      | acc       |             5 | degree_preserving - csp_lda |      0.0159 | -0.0027 |  0.0347 |      6 |   9 | 0.25   |      nan |
| sensorimotor_1000    | csp      | acc       |            10 | connectome - csp_lda        |     -0.0823 | -0.1007 | -0.0597 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | csp      | acc       |            10 | degree_preserving - csp_lda |     -0.0042 | -0.017  |  0.0078 |      4 |   9 | 0.6523 |      nan |
| sensorimotor_1000    | csp      | acc       |            20 | connectome - csp_lda        |     -0.0754 | -0.0977 | -0.0494 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | csp      | acc       |            20 | degree_preserving - csp_lda |      0.0007 | -0.0101 |  0.0124 |      5 |   9 | 0.9102 |      nan |
| sensorimotor_1000    | csp      | acc       |            40 | connectome - csp_lda        |     -0.0582 | -0.0781 | -0.0385 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | csp      | acc       |            40 | degree_preserving - csp_lda |      0.0082 | -0.0101 |  0.0234 |      7 |   9 | 0.25   |      nan |
| sensorimotor_1000    | csp      | acc       |            72 | connectome - csp_lda        |     -0.0476 | -0.0678 | -0.0289 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | csp      | acc       |            72 | degree_preserving - csp_lda |      0.0079 | -0.0123 |  0.0285 |      5 |   9 | 0.5703 |      nan |
| sensorimotor_1000    | envelope | acc       |             5 | connectome - csp_lda        |     -0.1207 | -0.1619 | -0.0774 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |             5 | degree_preserving - csp_lda |     -0.0967 | -0.1322 | -0.0607 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            10 | connectome - csp_lda        |     -0.178  | -0.2299 | -0.1225 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            10 | degree_preserving - csp_lda |     -0.1491 | -0.1944 | -0.1021 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            20 | connectome - csp_lda        |     -0.207  | -0.2669 | -0.143  |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            20 | degree_preserving - csp_lda |     -0.165  | -0.219  | -0.1096 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            40 | connectome - csp_lda        |     -0.2198 | -0.2781 | -0.1592 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            40 | degree_preserving - csp_lda |     -0.1693 | -0.2212 | -0.12   |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            72 | connectome - csp_lda        |     -0.2175 | -0.263  | -0.1734 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_1000    | envelope | acc       |            72 | degree_preserving - csp_lda |     -0.164  | -0.2114 | -0.1217 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | csp      | acc       |             5 | connectome - csp_lda        |     -0.0279 | -0.0458 | -0.0127 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | csp      | acc       |             5 | degree_preserving - csp_lda |      0.027  |  0.0087 |  0.046  |      7 |   9 | 0.0391 |      nan |
| sensorimotor_2000    | csp      | acc       |            10 | connectome - csp_lda        |     -0.0553 | -0.0668 | -0.0439 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | csp      | acc       |            10 | degree_preserving - csp_lda |      0.0082 | -0.0071 |  0.0226 |      7 |   9 | 0.3008 |      nan |
| sensorimotor_2000    | csp      | acc       |            20 | connectome - csp_lda        |     -0.0447 | -0.0632 | -0.0249 |      1 |   9 | 0.0078 |      nan |
| sensorimotor_2000    | csp      | acc       |            20 | degree_preserving - csp_lda |      0.0092 | -0.0026 |  0.0205 |      6 |   9 | 0.2031 |      nan |
| sensorimotor_2000    | csp      | acc       |            40 | connectome - csp_lda        |     -0.0243 | -0.0464 | -0.0042 |      3 |   9 | 0.1289 |      nan |
| sensorimotor_2000    | csp      | acc       |            40 | degree_preserving - csp_lda |      0.0149 | -0.0031 |  0.0297 |      7 |   9 | 0.1641 |      nan |
| sensorimotor_2000    | csp      | acc       |            72 | connectome - csp_lda        |     -0.013  | -0.0378 |  0.0096 |      3 |   9 | 0.3008 |      nan |
| sensorimotor_2000    | csp      | acc       |            72 | degree_preserving - csp_lda |      0.0123 | -0.01   |  0.0351 |      5 |   9 | 0.5703 |      nan |
| sensorimotor_2000    | envelope | acc       |             5 | connectome - csp_lda        |     -0.1202 | -0.1612 | -0.0774 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |             5 | degree_preserving - csp_lda |     -0.0904 | -0.1243 | -0.0562 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            10 | connectome - csp_lda        |     -0.1775 | -0.2324 | -0.1191 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            10 | degree_preserving - csp_lda |     -0.1408 | -0.1858 | -0.0942 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            20 | connectome - csp_lda        |     -0.1971 | -0.2553 | -0.1346 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            20 | degree_preserving - csp_lda |     -0.1541 | -0.2046 | -0.1027 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            40 | connectome - csp_lda        |     -0.2006 | -0.2531 | -0.1456 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            40 | degree_preserving - csp_lda |     -0.1598 | -0.2108 | -0.1119 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            72 | connectome - csp_lda        |     -0.1968 | -0.239  | -0.1556 |      0 |   9 | 0.0039 |      nan |
| sensorimotor_2000    | envelope | acc       |            72 | degree_preserving - csp_lda |     -0.1546 | -0.1985 | -0.1137 |      0 |   9 | 0.0039 |      nan |

## Leave-one-subject-out, connectome minus primary nulls

| subnet               | input   | measure   |   n_per_class | comparison                          |   mean_diff |   ci_lo |   ci_hi |   wins |   n |      p |   p_holm |
|:---------------------|:--------|:----------|--------------:|:------------------------------------|------------:|--------:|--------:|-------:|----:|-------:|---------:|
| central_complex_1000 | csp     | loso_acc  |             0 | connectome - degree_preserving      |     -0.0234 | -0.0323 | -0.0146 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp     | loso_acc  |             0 | connectome - reciprocity_preserving |     -0.0248 | -0.0359 | -0.0148 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp     | loso_acc  |             5 | connectome - degree_preserving      |     -0.0262 | -0.0399 | -0.012  |      1 |   9 | 0.0195 |   0.0195 |
| central_complex_1000 | csp     | loso_acc  |             5 | connectome - reciprocity_preserving |     -0.0227 | -0.0353 | -0.0111 |      1 |   9 | 0.0078 |   0.0156 |
| central_complex_1000 | csp     | loso_acc  |            10 | connectome - degree_preserving      |     -0.0246 | -0.0333 | -0.0155 |      0 |   9 | 0.0039 |   0.0078 |
| central_complex_1000 | csp     | loso_acc  |            10 | connectome - reciprocity_preserving |     -0.0198 | -0.0304 | -0.0097 |      1 |   9 | 0.0117 |   0.0117 |
| mushroom_body_1000   | csp     | loso_acc  |             0 | connectome - degree_preserving      |     -0.0051 | -0.0154 |  0.0032 |      3 |   9 | 0.4258 |   0.8516 |
| mushroom_body_1000   | csp     | loso_acc  |             0 | connectome - reciprocity_preserving |      0.0008 | -0.007  |  0.0086 |      5 |   9 | 0.8203 |   0.8516 |
| mushroom_body_1000   | csp     | loso_acc  |             5 | connectome - degree_preserving      |     -0.0026 | -0.0092 |  0.0038 |      3 |   9 | 0.4258 |   0.8516 |
| mushroom_body_1000   | csp     | loso_acc  |             5 | connectome - reciprocity_preserving |      0.002  | -0.0065 |  0.0113 |      5 |   9 | 1      |   1      |
| mushroom_body_1000   | csp     | loso_acc  |            10 | connectome - degree_preserving      |     -0.0023 | -0.0081 |  0.0044 |      2 |   9 | 0.3594 |   0.7188 |
| mushroom_body_1000   | csp     | loso_acc  |            10 | connectome - reciprocity_preserving |      0.0023 | -0.0068 |  0.011  |      5 |   9 | 0.6328 |   0.7188 |
| sensorimotor_1000    | csp     | loso_acc  |             0 | connectome - degree_preserving      |     -0.0223 | -0.0402 | -0.0058 |      2 |   9 | 0.0391 |   0.0781 |
| sensorimotor_1000    | csp     | loso_acc  |             0 | connectome - reciprocity_preserving |     -0.0149 | -0.0322 | -0.0005 |      3 |   9 | 0.1289 |   0.1289 |
| sensorimotor_1000    | csp     | loso_acc  |             5 | connectome - degree_preserving      |     -0.025  | -0.0367 | -0.0142 |      0 |   9 | 0.0039 |   0.0078 |
| sensorimotor_1000    | csp     | loso_acc  |             5 | connectome - reciprocity_preserving |     -0.0189 | -0.0337 | -0.0074 |      1 |   9 | 0.0078 |   0.0078 |
| sensorimotor_1000    | csp     | loso_acc  |            10 | connectome - degree_preserving      |     -0.0297 | -0.0444 | -0.0165 |      1 |   9 | 0.0078 |   0.0078 |
| sensorimotor_1000    | csp     | loso_acc  |            10 | connectome - reciprocity_preserving |     -0.0227 | -0.0356 | -0.012  |      0 |   9 | 0.0039 |   0.0078 |
