# Count the frames in which one sulfonate oxygen is close to NE2 of both His132 and His136.
import sys

from xvg_read import read_xvg

folder = sys.argv[1]
cutoff = float(sys.argv[2])

od1_132 = read_xvg(folder + "/ocs_OD1_132.xvg")
od1_136 = read_xvg(folder + "/ocs_OD1_136.xvg")
od2_132 = read_xvg(folder + "/ocs_OD2_132.xvg")
od2_136 = read_xvg(folder + "/ocs_OD2_136.xvg")
od3_132 = read_xvg(folder + "/ocs_OD3_132.xvg")
od3_136 = read_xvg(folder + "/ocs_OD3_136.xvg")

frames = len(od1_132)
count = 0
for i in range(frames):
    od1_holds_both = od1_132[i][1] < cutoff and od1_136[i][1] < cutoff
    od2_holds_both = od2_132[i][1] < cutoff and od2_136[i][1] < cutoff
    od3_holds_both = od3_132[i][1] < cutoff and od3_136[i][1] < cutoff
    if od1_holds_both or od2_holds_both or od3_holds_both:
        count = count + 1

share = round(100.0 * count / frames, 1)
print("frames:", frames)
print("frames in which one oxygen holds both histidines:", count)
print("share:", share, "%")
