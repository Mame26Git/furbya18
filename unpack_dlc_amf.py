import os
import struct

dlc_file = "DLC_0000.bin"  # Change to "tu003250.dlc" to check the other file
out_dir = "a18_out"
os.makedirs(out_dir, exist_ok=True)

with open(dlc_file, "rb") as f:
    data = f.read()

# GeneralPlus .a18 files start with a 4-byte little-endian data length followed by 0x00 0x3E (16000 Hz)
count = 0
idx = 0
while idx < len(data) - 8:
    if data[idx + 4 : idx + 6] == b"\x00\x3e":
        payload_len = struct.unpack("<I", data[idx : idx + 4])[0]
        total_len = payload_len + 4
        if 64 <= payload_len <= len(data) - idx:
            out_path = os.path.join(out_dir, f"{os.path.splitext(dlc_file)[0]}_track_{count:03d}.a18")
            with open(out_path, "wb") as out:
                out.write(data[idx : idx + total_len])
            print(f"Extracted {out_path} ({total_len} bytes)")
            count += 1
            idx += total_len
            continue
    idx += 1

if count == 0:
    print("No .a18 audio tracks found.")
else:
    print(f"Done! Extracted {count} .a18 audio files to '{out_dir}'.")
