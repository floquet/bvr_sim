#!/usr/bin/env python3

from pathlib import Path
import jsbsim

root = Path(__file__).resolve().parents[2]
root = root / "bvr_sim/resources/jsbsim"
script = root / "aircraft/global5000/scripts/trim-cruise.xml"

print("JSBSim:", jsbsim.__version__)
print("Resource root:", root)
print("Script:", script)

fdm = jsbsim.FGFDMExec(str(root))

if not fdm.load_script(str(script)):
    raise RuntimeError("Script loading failed")

if not fdm.run_ic():
    raise RuntimeError("Initialization failed")

steps = 0
while fdm.run():
    steps += 1

print("Completed integration steps:", steps)
print("Final simulation time:", fdm.get_sim_time())
