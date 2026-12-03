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

## How to run

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/maria-lagerholm/defa-ptka-md/blob/main/defa_apo_md.ipynb)

The notebook runs in Google Colab and drives the cluster Arrhenius over one SSH connection.

### Have ready

1. Your phone with the app that gives the Arrhenius verification code.
2. Three values: your Arrhenius user name, your GPU project account, and your project folder under `/nobackup/proj/disk/`.

### Launch

3. Click the "Open In Colab" badge above.
4. Click "Copy to Drive" at the top. You now work in your own copy.

### Setup

5. Click the key in the left bar of Colab. Add three secrets and switch on "Notebook access" for each:

| Name | Value |
| --- | --- |
| `CLUSTER_USER` | your Arrhenius user name |
| `ACCOUNT` | your GPU project account |
| `ROOT` | your run folder, such as `/nobackup/proj/disk/your_project/defa-ptka` |

   Secrets are stored in your Google account. They are not part of the notebook, and nobody else sees them.
6. In the Setup cell, leave `MODEL` as `ocs90`, or change it to `cys90`.
7. Run the cell with the play button or Shift+Enter. It prints the settings.

### Step 1: connect

8. Run the first cell of Step 1. It only defines the connection.
9. Run the cell `connect()`.
10. Type your Arrhenius password in the box and press Enter. The password is not stored in the notebook.
11. Type the verification code from your phone and press Enter.
12. The cell prints the name of the login node. You are connected, and no more passwords are asked in this session.
13. Run the next cell. It defines `run_step` and `fetch`.

### Steps 2 to 12: run on Arrhenius

14. Go down the notebook one step at a time. Each step has two cells. Run the first; it writes the script. Run the second; it sends the script to Arrhenius and shows the output.
15. Compare the output with the line of text under the cell. That line says what to expect.
16. A cell with `gpu=True` waits for a free GPU node. It keeps spinning until the node is free.
17. Steps 6, 7, 8 and 9 submit a job and return at once. Run the Step 10 cell to see the queue. Go on only when the job has left the queue.
18. After the Step 7 job, run Step 7b. After the Step 8 job, run Step 8b.
19. Step 9 is the 200 ns run and takes about 7 h. You can close the browser; the job runs on Arrhenius without Colab.

### Coming back later

20. Colab forgets everything when the session ends. Open your copy from Google Drive.
21. Run the Setup cell and the three cells of Step 1, and log in again.
22. Run the first cell of Step 3, which writes `step03_gpu.sh`. Every GPU step needs it.
23. Continue from the step you had reached: run its two cells. Do not rerun the earlier steps.

### Results

24. After Step 12b, run the `fetch()` cell. It copies the tables into `data`.
25. Run the Step 13 cells. They draw the figures into `figures`.
26. Run Step 14, then `fetch()` once more, then Step 14b.

### The second model

27. Change `MODEL` in the Setup cell to the other model.
28. Run the Setup cell and the two definition cells of Step 1 again; do not run `connect()` again. Then repeat from Step 4.

### If something fails

| What you see | What to do |
| --- | --- |
| `connect()` stops with TIMEOUT | wrong password or code; run the cell again |
| `Control socket connect ... No such file` | the connection has closed; run `connect()` again |
| a script is "not found" on the cluster | run the first cell of that step, then the second |
