# Write the first model of a cluster PDB file, the centre of the largest cluster, with the chain named B.
import sys

source = sys.argv[1]
prefix = sys.argv[2]

KEEP = 1
CHAIN = "B"

model = 0
output = None
for line in open(source):
    if line.startswith("MODEL"):
        model = model + 1
        if model <= KEEP:
            output = open(prefix + str(model) + ".pdb", "w")
        continue
    if model < 1 or model > KEEP:
        continue
    if line.startswith("ATOM"):
        output.write(line[:21] + CHAIN + line[22:])
    if line.startswith("ENDMDL"):
        output.write("END\n")
        output.close()
        print("wrote", prefix + str(model) + ".pdb")
