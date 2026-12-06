# Molecular dynamics of iron free DefA

Commands and plots for two models of iron free DefA of *Bacillus subtilis* (UniProt P94462), simulated for 200 ns each with GROMACS 2026.3 and CHARMM36m.

| Model | Cys90 |
| --- | --- |
| `ocs90` | oxidised to sulfonic acid |
| `cys90` | unchanged |

## Contents

| Path | What it holds |
| --- | --- |
| `defa_apo_md.ipynb` | every step as cells with one task in each, namely the cluster commands, run on Arrhenius from the notebook, and the plots |
| `known_hosts` | the public key of the Arrhenius login node |
| `data` | the result tables of both models |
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
6. Run the four Setup cells, one at a time, with the play button or Shift+Enter. In the cell "Choose the model", leave `MODEL` as `ocs90`, or change it to `cys90`. The last cell prints the settings.

### How the notebook is built

Every cell does one task. The text above a cell says what it does. The text below it says what to expect. The first line of a cell says where it runs.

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
17. After the Step 7 job, run Step 7b. After the Step 8 job, run Step 8b.
18. Step 9 is the 200 ns run and takes about 7 h. You can close the browser; the job runs on Arrhenius without Colab.

### Coming back later

19. Colab forgets everything when the session ends. Open your copy from Google Drive.
20. Run the Setup cells and the cells of Step 1, and log in again.
21. Continue from the cell you had reached. Do not rerun the earlier cells.

### Results

22. After Step 12b, run the two cells under "Fetch the tables". They copy the tables into `data`.
23. Run the Step 13 cells. They draw the figures into `figures`.
24. Run Step 14, then the cell "Fetch" once more, then Step 14b.

### The second model

25. Change `MODEL` in the Setup cell "Choose the model" to the other model.
26. Run that cell and the next one, "Write the settings file". Do not run `connect()` again. Then repeat from Step 4.

### If something fails

| What you see | What to do |
| --- | --- |
| `connect()` stops with TIMEOUT | wrong password or code; run the cell again |
| `Control socket connect ... No such file` | the connection has closed; run `connect()` again |
| `UsageError: Cell magic %%cluster not found` | Colab has restarted; run the Setup cells and the cells of Step 1 again |
