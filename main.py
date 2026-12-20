import os

os.umask(0o022)
name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    tokens = f.read().split()

# Parity comes from the last digit alone, so odd integers (even ones with
# 1,000 digits) are never converted. ASCII digit bytes keep the digit's
# parity ('0' is 48), so the last byte's low bit is the number's low bit.
# Only even tokens go through int(), and Python's exact big integers make
# each square and the running sum exact at any size.
total = 0
for token in tokens:
    if not token[-1] & 1:
        value = int(token)
        total += value * value

with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(str(total).encode() + b"\n")
