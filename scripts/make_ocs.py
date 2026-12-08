# Turn Cys90 of defa.pdb into cysteine sulfonic acid (OCS) and write defa_ocs.pdb.
from oxygen_positions import oxygen_positions

RESIDUE = 90
OXYGEN_NAMES = ["OD1", "OD2", "OD3"]
OXYGEN_LINE = "ATOM  %5d  %-3s OCS %s%4d    %8.3f%8.3f%8.3f  1.00  0.00           O"

lines = open("defa.pdb").read().splitlines()

atoms = {}
for line in lines:
    if line.startswith("ATOM") and int(line[22:26]) == RESIDUE:
        name = line[12:16].strip()
        x = float(line[30:38])
        y = float(line[38:46])
        z = float(line[46:54])
        atoms[name] = [x, y, z]

oxygens = oxygen_positions(atoms["CA"], atoms["CB"], atoms["SG"])

output = []
serial = 0
for line in lines:
    if not line.startswith("ATOM"):
        output.append(line)
        continue
    in_residue = int(line[22:26]) == RESIDUE
    if in_residue:
        line = line[:17] + "OCS" + line[20:]
    serial = serial + 1
    output.append(line[:6] + "%5d" % serial + line[11:])
    if in_residue and line[12:16].strip() == "SG":
        chain = line[21]
        for i in range(3):
            serial = serial + 1
            x = oxygens[i][0]
            y = oxygens[i][1]
            z = oxygens[i][2]
            output.append(OXYGEN_LINE % (serial, OXYGEN_NAMES[i], chain, RESIDUE, x, y, z))

open("defa_ocs.pdb", "w").write("\n".join(output) + "\n")
print("wrote defa_ocs.pdb with", serial, "atoms; residue", RESIDUE, "is now OCS")
