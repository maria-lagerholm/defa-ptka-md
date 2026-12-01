# Molecular dynamics of iron free DefA

Commands and plots for two models of iron free DefA of *Bacillus subtilis* (UniProt P94462), simulated for 200 ns each with GROMACS 2026.3 and CHARMM36m.

| Model | Cys90 |
| --- | --- |
| `ocs90` | oxidised to sulfonic acid |
| `cys90` | unchanged |

## Contents

| Path | What it holds |
| --- | --- |
| `defa_apo_md.ipynb` | every step as one cell: the cluster commands and the plots |
| `data` | the result tables of both models |
| `scripts` | the Python helpers the steps call |

## Use

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maria-lagerholm/defa-ptka-md/blob/main/defa_apo_md.ipynb)

Run all cells. The cells of Steps 1 to 12 and 14 write shell scripts into `cluster`; run those on a cluster with a GPU after editing `cluster/settings.sh`. The cells of Steps 13 and 14b draw the figures into `figures`.
