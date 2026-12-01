# List the residues whose RMSF is above the mean plus one standard deviation.
import math
import sys

from xvg_read import read_xvg

rows = read_xvg(sys.argv[1])
count = len(rows)

total = 0.0
for row in rows:
    total = total + row[1]
mean = total / count

squares = 0.0
for row in rows:
    squares = squares + (row[1] - mean) * (row[1] - mean)
sd = math.sqrt(squares / count)

cutoff = mean + sd

print("residues:", count)
print("mean RMSF:", round(mean, 4), "nm")
print("SD:", round(sd, 4), "nm")
print("cutoff:", round(cutoff, 4), "nm")
print("mobile residues:")
for row in rows:
    if row[1] > cutoff:
        print(int(row[0]), row[1])
