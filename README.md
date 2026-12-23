# Why a fly connectome loses to random graphs as an EEG reservoir

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25547322.svg)](https://doi.org/10.5281/zenodo.25547322)

Code, raw results and frozen protocols for the preprint (Shixiang Wang, 2026): [doi:10.5281/zenodo.25547322](https://doi.org/10.5281/zenodo.25547322), also in [`paper/`](paper/main.pdf).

Subnetworks of the male *Drosophila* connectome (MaleCNS v1.0) serve as fixed echo state reservoirs that decode human EEG. They lose to degree-preserving
random graphs. This repository edits the graph, one property at a time, to find out why.

```
EEG -> CSP sources -> mu/beta envelopes (25 Hz) -> fixed reservoir (input neurons -> network -> readout neurons) -> ridge classifier, 4 classes
```

## Why this repository exists

I made this repository to save later researchers time and to give them a reference point, including for what did not work.

## Findings

| | Discovery: BCI IV 2a (9 subjects) | Replication 1: Zhou et al. (20) | Replication 2: High-Gamma (14) |
|---|---|---|---|
| Sensorimotor: random graph minus connectome | +7.8 points | +3.1 | +7.5 |
| Sensorimotor: shorter input-to-readout paths minus control | **+6.2** | +1.9, not replicated | **+6.2**, replicated |
| Central complex: random graph minus connectome | +4.4 | +0.9 | +3.7 |
| Central complex: shuffled weights minus connectome | **+2.7** | +0.7, not replicated | **+2.2**, replicated |

These numbers come from experiment 14, in which the spatial filters (CSP) are refitted inside every tuning fold. Experiments 4-13 fitted them before the folds were
split; no test data were involved, and every verdict is the same with both ([`docs/results_exp14`](docs/results_exp14/README.md)).

The tests were frozen before each replication, and both replications are always reported together. Most subjects of replication 1 decode near chance.
Replication 2 uses executed movement and same-day testing.

Two design choices were checked afterwards (experiment 13). The sensorimotor result is the same whether glutamate is counted as inhibitory (main setting) or
excitatory. The central complex result is fragile: with excitatory glutamate no clear deficit remains (+0.3 points), and when no readout neuron receives EEG
directly the gap shrinks (+2.4 and +2.1) and shuffling the weights gains 1.0 point, significant on High-Gamma only. Shuffling has no
clear effect at 500 neurons. Summary: [`docs/mechanism_summary.md`](docs/mechanism_summary.md).

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
pytest -q                                                            # synthetic data, about 10 s

python scripts/analyze_exp12.py --runs bluebear_results_exp12 --out /tmp/exp12   # statistics of replication 2 from the raw results
python paper/make_figure.py                                          # Figure 1

scripts/download_connectome.sh data/malecns-v1.0                     # to run the experiments themselves
python scripts/extract_subnets.py --data-dir data/malecns-v1.0
python scripts/run_decoding.py --subjects 1 --subnet data/subnets/sensorimotor_1000 --norm fro --seeds 0 \
    --wirings connectome degree_preserving hops_short hops_short_sham shuffled_weights --out results/s1.csv
```

BCI IV 2a downloads through MOABB on first use (about 1.6 GB). The other two data sets: `scripts/prepare_zhou2020.py`, `scripts/prepare_highgamma.py`.

## Layout

| Path | Content |
|---|---|
| `flyres/` | the package: connectome loading, graph edits (`nulls.py`), reservoir (`esn.py`), EEG loaders and features, decoder and tuning |
| `scripts/` | one runner per kind of experiment and one `analyze_exp*.py` per experiment |
| `slurm/` | job scripts for a Slurm cluster (written for BlueBEAR; pass your own `ACCOUNT`) |
| `docs/` | protocols and a report per experiment |
| `bluebear_results_exp*/` | raw results, one CSV per subject and subnetwork |
| `paper/` | LaTeX source, figure script and PDF |

## Experiments

| | Question | Report |
|---|---|---|
| 4, 5 | Does the normalisation or reciprocity explain the deficit? No. | [`docs/results_exp4`](docs/results_exp4/README.md) |
| 6 | Does the connectome help with few trials or across subjects? No. | [`docs/results_exp6`](docs/results_exp6/) |
| 7 | Which graph and state statistics go with the deficit? | [`docs/results_exp7`](docs/results_exp7/README.md) |
| 8 | Is the dense reciprocal core the cause? No. | [`docs/results_exp8`](docs/results_exp8/README.md) |
| 9 | Is path length the cause? Largely, on the smaller sensorimotor subnetworks. | [`docs/results_exp9`](docs/results_exp9/README.md) |
| 10 | What is left? Weight placement, on the central complex. | [`docs/results_exp10`](docs/results_exp10/README.md) |
| 11 | Frozen replication 1: neither cause replicates. | [`protocol`](docs/exp11_protocol.md), [`docs/results_exp11`](docs/results_exp11/README.md) |
| 12 | Frozen replication 2: both causes replicate. | [`protocol`](docs/exp12_protocol.md), [`docs/results_exp12`](docs/results_exp12/README.md) |
| 13 | Do the claims depend on input/readout overlap or the sign of glutamate? Sensorimotor: no (sign). Central complex: largely. | [`protocol`](docs/exp13_protocol.md), [`docs/results_exp13`](docs/results_exp13/README.md) |
| 14 | Do the main results hold when CSP is refitted inside every tuning fold? Yes. | [`protocol`](docs/exp14_protocol.md), [`docs/results_exp14`](docs/results_exp14/README.md) |

Experiments 1-3 were pilots (`docs/results_20261220/`); some notes there describe an earlier setting. Cluster logs are not included.

## Data sources

- MaleCNS v1.0 connectome (Janelia / Google, Cell 2026): `gs://flyem-male-cns/v1.0/connectome-data/flat-connectome/`
- BCI Competition IV 2a (Graz), via MOABB `BNCI2014_001`
- Zhou et al. 2021, seven-session motor imagery (Zenodo 18988317, CC-BY 4.0)
- High-Gamma Dataset, Schirrmeister et al. 2017 (GIN robintibor/high-gamma-dataset, CC-BY 4.0)

## Licence and use of AI

Code: MIT ([`LICENSE`](LICENSE)). Paper, documentation and results: CC BY 4.0 ([`LICENSE-CC-BY-4.0.md`](LICENSE-CC-BY-4.0.md)). To cite, see
[`CITATION.cff`](CITATION.cff) or use:

> Wang, S. (2026). Why a fly connectome loses to random graphs as an EEG reservoir. Zenodo. https://doi.org/10.5281/zenodo.25547322

Most of the code and the first draft of the text were written with a generative AI system (Claude, Anthropic) under the author's direction. I take responsibility
for the content, but AI-assisted work can contain errors that are easy to miss. Please use your own judgement and do not take the code, numbers or text on trust:
rerun the analysis scripts on the raw results before you build on them, and open an issue if something looks wrong.
