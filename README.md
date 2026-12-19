# Molecular dynamics of iron free DefA

Commands and plots for two models of iron free DefA of *Bacillus subtilis* (UniProt P94462), simulated five times for 200 ns each with GROMACS 2026.3 and CHARMM36m. The shapes that come out are docked to the kinase PtkA in the [docking repository](https://github.com/maria-lagerholm/defa-ptka-docking), to find the place DefA occupies on PtkA. The aim is a peptide that binds the kinase and inhibits it, as DefA does, because in *B. subtilis* less kinase activity gives a better pellicle. [Shi et al. (2024)](https://doi.org/10.1073/pnas.2321890121) write that "high levels of PtkA activity are known to destabilize *B. subtilis* pellicle formation, which leads to higher sensitivity to oxidative stress". An earlier version of this repository required the peptide to leave the ATP pocket and the TkmA activator site clear, and that requirement is withdrawn. Inhibition needs the C-terminal helix of DefA, residues 156 to 160, so the tail measured here is part of the design and not a loose end.

Two candidate chemical states of the iron free enzyme are simulated, one model each. [Rajagopalan and Pei (1998)](https://doi.org/10.1074/jbc.273.35.22305) show that oxygen oxidises the bound Fe2+ to Fe3+, which then leaves, and that Cys90 is oxidised to a sulfonic acid in part of the protein, never in more than half of a sample. That work used purified *Escherichia coli* deformylase in a test tube. How much of either state a living *B. subtilis* cell holds has not been measured, so neither is treated as the majority here.

| Model | Cys90 | His132 | His136 | Runs of 200 ns |
| --- | --- | --- | --- | --- |
| `ocs90` | oxidised to sulfonic acid | HSP | HSE | five, done, in `ocs90` and `ocs90_r2` to `ocs90_r5` |
| `cys90p` | unchanged | HSP | HSE | five, done, in `cys90p` and `cys90p_r2` to `cys90p_r5` |

The two models differ only in the oxidation of Cys90. A difference that all five runs show is read as an effect of the oxidation, for the histidine forms chosen and the 200 ns sampled. Step 4.4 of the notebook gives the evidence for the histidine forms, and Step 15 lists the results and the open points.

## Units and words

Every unit and special word of this page is explained here once.

| Unit | Meaning |
| --- | --- |
| A or Å | ångström, a length. 1 A is 0.1 nm. Structure files and docking programs use it. |
| Å² | square ångström, an area. A square with sides of 1 A. |

| Word | Meaning |
| --- | --- |
| backbone | the chain of atoms that runs through all residues and gives the protein its fold. |
| side chain | the group of atoms that hangs off the backbone and differs between the amino acids. |
| simulation, run | a calculation that moves all atoms step by step and so shows how the protein moves in water. |
| CHARMM36m | the force field, a table of rules that says how strongly atoms attract and repel each other. |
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
| pKa | the pH at which half of the copies of a group carry their extra hydrogen. At a higher pH most copies have lost it. |
| PROPKA | a program that predicts the pKa of each residue from the structure. |
| periodic copy | the simulation box repeats in all directions, so the protein has copies of itself as neighbours. It must not touch them. |
| docking | a calculation that places two proteins against each other to find where they bind. |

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
