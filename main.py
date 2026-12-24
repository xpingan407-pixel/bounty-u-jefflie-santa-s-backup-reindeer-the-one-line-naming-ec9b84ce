import os

output_dir = "/output"  # sandbox root
os.makedirs(output_dir, exist_ok=True)

entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w") as f:
    f.write("Plan B, the reindeer who has memorised the route because Rudolph only works one night a year and everyone pretends that is fine.")