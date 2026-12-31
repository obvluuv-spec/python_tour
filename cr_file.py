import subprocess
import sys

if len(sys.argv[1:]) > 0:
    for name in sys.argv[1:]:
        subprocess.run(["touch", name])
        print(f"File created: {name}")
else: sys.exit("There is no filename!")
