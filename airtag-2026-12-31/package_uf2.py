"""Package one personal nRF52840 UF2 locally. Never writes to a device."""
import argparse
import struct
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("binary", type=Path)
p.add_argument("keyfile", type=Path)
p.add_argument("destination", type=Path)
args = p.parse_args()
image = args.binary.read_bytes()
keys = args.keyfile.read_bytes()
marker = b"OFFLINEFINDINGPUBLICKEYHERE!"
if len(keys) != 29 or keys[0] != 1:
    p.error("Expected a single-device Macless Haystack v3.1.0 keyfile")
if image.count(marker) != 1 or b'CDC_ACM_0' not in image:
    p.error("Expected the unpersonalized tracker-kit zephyr.bin")
sp, pc = struct.unpack_from("<II", image)
base = 0x26000
if not (0x20000000 < sp <= 0x20040000 and base <= pc < base+len(image) and pc%2):
    p.error("Unexpected load address or entry point")
image = image.replace(marker, keys[1:])
count = (len(image)+255)//256
if base+count*256 > 0xf4000 or args.destination.suffix.lower() != '.uf2':
    p.error("Check application size and output extension")
with args.destination.open("xb") as out:
    for i in range(count):
        out.write(struct.pack("<8I", 0x0a324655, 0x9e5d5157, 0x2000,
                              base+256*i, 256, i, count, 0xada52840))
        out.write(image[i*256:i*256+256].ljust(476,b"\0"))
        out.write(struct.pack("<I",0x0ab16f30))
