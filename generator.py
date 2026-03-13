import hashlib

flag = b"SECURINETSEPS{eNtr0py_1s_5n_Illu5ion}"

def rot47(text_bytes):
    result = []
    for b in text_bytes:
        if 33 <= b <= 126:
            result.append(33 + ((b - 33 + 47) % 94))
        else:
            result.append(b)
    return bytes(result)


rot_bytes = rot47(flag)


key = hashlib.md5(b"backup").hexdigest()[:5].encode()
xored = bytes(rot_bytes[i] ^ key[i % len(key)] for i in range(len(rot_bytes)))

ciphertext = xored.hex()

lines = [ciphertext[i:i+32] for i in range(0, len(ciphertext), 32)]
final_ciphertext = "\n".join(lines)

with open("flag.txt.enc", "w") as f:
    f.write(final_ciphertext)
