import json
import os
import pprint
from furby import dlc

D = dlc("tu003150.dlc")

out_dir = "extracted_sections"
os.makedirs(out_dir, exist_ok=True)

def make_serializable(obj):
    if isinstance(obj, bytes):
        return obj.hex()
    if isinstance(obj, dict):
        return {str(k): make_serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [make_serializable(i) for i in obj]
    if hasattr(obj, "__dict__"):
        return make_serializable(obj.__dict__)
    return obj

for name, section in D.dlc_sections.items():
    if name == "AMF":
        continue


    raw_path = os.path.join(out_dir, f"tu003150.{name}.bin")
    with open(raw_path, "wb") as f:
        f.write(section.rawbytes)

json_path = os.path.join(out_dir, f"tu003150.{name}.json")
data = {k: v for k, v in section.__dict__.items() if k != "rawbytes"}
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(make_serializable(data), f, indent=2)



    print(f"Exported {name} -> {raw_path} & {json_path}")

print("Done extracting this dlc, how great!")