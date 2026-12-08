# Molecular dynamics of iron free DefA

Commands and plots for two models of iron free DefA of *Bacillus subtilis* (UniProt P94462), simulated five times for 200 ns each with GROMACS 2026.3 and CHARMM36m.

| Model | Cys90 | His132 | His136 | Runs of 200 ns |
| --- | --- | --- | --- | --- |
| `ocs90` | oxidised to sulfonic acid | HSP | HSE | five, done, in `ocs90` and `ocs90_r2` to `ocs90_r5` |
| `cys90p` | unchanged | HSP | HSE | five, done, with the same five seed values as `ocs90` |

The two models differ only in the oxidation of Cys90. A difference that all five runs show is read as an effect of the oxidation, for the histidine forms chosen and the 200 ns sampled. Step 4.4 of the notebook gives the evidence for the histidine forms, and Step 15 lists the results and the open points.

## Units and words

Every unit and special word of this page is explained here once.

| Unit | Meaning |
| --- | --- |
| nm | nanometre, a length. One nm is a millionth of a millimetre. Distances between atoms are given in nm. |
| A or Å | ångström, a length. 1 A is 0.1 nm. Structure files and docking programs use it. |
| Å² | square ångström, an area. A square with sides of 1 A. |
| ns | nanosecond, a time. One ns is a billionth of a second. |
| ps | picosecond, a time. 1000 ps make 1 ns. |
| K | kelvin, a temperature. 310.15 K is 37 °C, the temperature of the body. |

| Word | Meaning |
| --- | --- |
| residue | one amino acid in the protein chain. DefA has 160, numbered 1 to 160. Cys90 is the cysteine at position 90. |
| backbone | the chain of atoms that runs through all residues and gives the protein its fold. |
| side chain | the group of atoms that hangs off the backbone and differs between the amino acids. |
| simulation, run | a calculation that moves all atoms step by step and so shows how the protein moves in water. |
| frame | the positions of all atoms at one moment of a run, like one picture of a film. |
| trajectory | all frames of one run in order, the film itself. |
| seed | a number that picks the random starting speeds of the atoms. |
| GROMACS | the program that runs the simulation. |
| CHARMM36m | the force field, a table of rules that says how strongly atoms attract and repel each other. |
| NVT, NPT | two short warm up stages. In NVT the temperature is set. In NPT the pressure is set as well. |
| RMSD | root mean square deviation. One number that says how far a shape lies from another shape, as an average over the atoms. 0 means identical. |
| RMSF | root mean square fluctuation. For each residue, how far it moves around its mean position during a run. |
| radius of gyration | a measure of the size of the protein. It grows when the protein opens up. |
| core | the rigid part of DefA, residues 5 to 62 and 68 to 150. |
| tail | the last ten residues, 151 to 160, which move freely. |
| cluster | a group of frames with nearly the same shape. |
| centre | the frame in the middle of a cluster. It stands for the whole cluster. |
| cutoff | a limit. Two frames closer than the cutoff count as the same shape. |
| hydrogen bond | a weak bond in which a hydrogen atom sits between two atoms, here a nitrogen and an oxygen. |
| salt bridge | a hydrogen bond between a positive and a negative group. |
| contact | two atoms closer than 0.35 nm. A hydrogen bond needs a contact, but a contact does not prove one, because the hydrogen must also point from one atom to the other. Cell 12a.6 of the notebook counts hydrogen bonds with the angle included. |
| pH | a number that says how acid a solution is. 7 is neutral. |
| pKa | the pH at which half of the copies of a group carry their extra hydrogen. At a higher pH most copies have lost it. |
| PROPKA | a program that predicts the pKa of each residue from the structure. |
| periodic copy | the simulation box repeats in all directions, so the protein has copies of itself as neighbours. It must not touch them. |
| docking | a calculation that places two proteins against each other to find where they bind. |
| AlphaFold | a program that predicts the fold of a protein from its sequence. |

## Contents

| Path | What it holds |
| --- | --- |
| `defa_apo_md.ipynb` | every step as cells with one task in each, namely the cluster commands, run on Arrhenius from the notebook, and the plots |
| `known_hosts` | the public key of the Arrhenius login node |
| `data` | the result tables of all ten runs |
| `scripts` | the Python helpers the steps call |

## How to run

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maria-lagerholm/defa-ptka-md/blob/main/defa_apo_md.ipynb)

The notebook runs in Google Colab and drives the cluster Arrhenius over one SSH connection.

### Have ready

1. Your phone with the app that gives the Arrhenius verification code.
2. Three values, namely your Arrhenius user name, your GPU project account, and your project folder under `/nobackup/proj/disk/`.

### Launch

3. Click the "Open In Colab" badge above.
4. Click "Copy to Drive" at the top. You now work in your own copy.

### Setup

5. Click the key in the left bar of Colab. Add three secrets and switch on "Notebook access" for each.

| Name | Value |
| --- | --- |
| `CLUSTER_USER` | your Arrhenius user name |
| `ACCOUNT` | your GPU project account |
| `ROOT` | your run folder, such as `/nobackup/proj/disk/your_project/defa-ptka` |

   Secrets are stored in your Google account. They are not part of the notebook, and nobody else sees them.
6. Run the four Setup cells, one at a time, with the play button or Shift+Enter. In the cell "Choose the model", leave `MODEL` as `ocs90`, or change it to `cys90p`. The last cell prints the settings.

### How the notebook is built

Every cell does one task. The text above a cell says what it does. The text below it describes the result. The first line of a cell says where it runs.

| First line | Where the cell runs |
| --- | --- |
| `%%cluster` | on the login node of Arrhenius, in the run folder |
| `%%gpu` | on a GPU node of Arrhenius, in the run folder, with GROMACS loaded |
| anything else | in Colab |

### Step 1, connect

7. Run the cells 1.1 to 1.3. They only define the connection.
8. Run the cell 1.4, `connect()`.
9. Type your Arrhenius password in the box and press Enter. The password is not stored in the notebook.
10. Type the verification code from your phone and press Enter.
11. The cell prints the name of the login node. You are connected, and no more passwords are asked in this session.
12. Run the cells 1.5 to 1.8. The last one prints the login node and your run folder.

### Steps 2 to 12, run on Arrhenius

13. The figures of the finished runs are already shown in the notebook under Step 13, so you can read them without running anything.
14. Go down the notebook one cell at a time. Compare the output with the text under the cell.
15. A `%%gpu` cell waits for a free GPU node. It keeps spinning until the node is free.
16. The cells 6.4, 7.3, 8.3 and 9.3 submit a job and return at once. Run the cell 10.1 to see the queue. Go on only when the job has left the queue.
17. After the Step 7 job, run the check 7.4 and then Step 7b. After the Step 8 job, run the check 8.4 and then Step 8b. A check that fails stops with an error.
18. Step 9 is the 200 ns run and takes about 7 h. You can close the browser; the job runs on Arrhenius without Colab.

### Coming back later

19. Colab forgets everything when the session ends. Open your copy from Google Drive.
20. Run the Setup cells and the cells of Step 1, and log in again.
21. Continue from the cell you had reached. Do not rerun the earlier cells.

### Results

22. After Step 12b, run the two cells under "Fetch the tables". They copy the tables into `data`.
23. Run the Step 13 cells. They draw the figures into `figures`.
24. Run Step 14 and then Step 14b. The cell 14.6 copies the cluster tables into `data`.

### The second model

25. Change `MODEL` in the Setup cell "Choose the model" to the other model.
26. Run that cell and the next one, "Write the settings file". Do not run `connect()` again. Then repeat from Step 4.
