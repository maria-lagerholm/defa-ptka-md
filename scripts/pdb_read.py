# Read the atoms of a PDB file, and find one atom by chain, residue number and name.
def read_atoms(file_name):
    atoms = []
    for line in open(file_name):
        if line.startswith("ENDMDL"):
            break
        if not line.startswith("ATOM") and not line.startswith("HETATM"):
            continue
        if line[16] != " " and line[16] != "A":
            continue
        atom = {}
        atom["name"] = line[12:16].strip()
        atom["residue"] = line[17:20].strip()
        atom["chain"] = line[21]
        atom["number"] = int(line[22:26])
        atom["position"] = [float(line[30:38]), float(line[38:46]), float(line[46:54])]
        atoms.append(atom)
    return atoms


def find_atom(atoms, chain, number, name):
    for atom in atoms:
        if atom["chain"] == chain and atom["number"] == number and atom["name"] == name:
            return atom
    return None
