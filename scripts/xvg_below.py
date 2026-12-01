# Count the rows of an xvg table whose second column is below a limit.
import sys

from xvg_read import read_xvg

file_name = sys.argv[1]
cutoff = float(sys.argv[2])

rows = read_xvg(file_name)
count = 0
for row in rows:
    if row[1] < cutoff:
        count = count + 1

share = round(100.0 * count / len(rows), 1)
print("frames:", len(rows))
print("frames below", cutoff, "nm:", count)
print("share:", share, "%")
