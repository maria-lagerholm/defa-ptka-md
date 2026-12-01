# Read the number rows of a GROMACS xvg table.
def read_xvg(file_name):
    rows = []
    for line in open(file_name):
        if line.startswith("#") or line.startswith("@"):
            continue
        row = []
        for field in line.split():
            row.append(float(field))
        rows.append(row)
    return rows
