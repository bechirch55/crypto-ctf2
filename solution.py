import hashlib

hex_data = (
    "10444016164c4d4615114011167c0349"
    "75716f747e00527405500f0248080976"
    "560a750b7e"
)
decoded = bytes.fromhex(hex_data)
key = hashlib.md5(b"backup").hexdigest()[:5].encode()
xored = bytes(
    decoded[i] ^ key[i % len(key)]
    for i in range(len(decoded))
)

def rot47_bytes(data):
    out = bytearray()
    for b in data:
        if 33 <= b <= 126:
            out.append(33 + ((b - 33 + 47) % 94))
        else:
            out.append(b)
    return bytes(out)
flag = rot47_bytes(xored)
print(flag.decode())
