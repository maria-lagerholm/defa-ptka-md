# Molecular dynamics of iron free DefA

Commands and plots for two models of iron free DefA of *Bacillus subtilis* (UniProt P94462), simulated for 200 ns each with GROMACS 2026.3 and CHARMM36m.

| Model | Cys90 |
| --- | --- |
| `ocs90` | oxidised to sulfonic acid |
| `cys90` | unchanged |

## Contents

| Path | What it holds |
| --- | --- |
| `defa_apo_md.ipynb` | every step as cells: the cluster commands, run on Arrhenius from the notebook, and the plots |
| `known_hosts` | the public key of the Arrhenius login node |
| `data` | the result tables of both models |
| `scripts` | the Python helpers the steps call |

## Use

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maria-lagerholm/defa-ptka-md/blob/main/defa_apo_md.ipynb)

Set `CLUSTER_USER`, `ACCOUNT` and `ROOT` in the Setup cell. Step 1 asks for the Arrhenius password and the verification code once and keeps one connection open. In Steps 2 to 12 and 14, one cell writes a shell script into `cluster` and the next cell runs it on Arrhenius. The Fetch cell copies the result tables into `data`. The cells of Steps 13 and 14b draw the figures into `figures`.

Run the cells one at a time. The batch jobs of Steps 6 to 9 must finish before the next step starts; Step 10 shows the queue.
