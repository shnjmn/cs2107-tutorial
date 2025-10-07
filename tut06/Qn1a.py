from Crypto.Cipher import AES
from Crypto.Hash import HMAC, SHA256
from Crypto.Random import get_random_bytes
from Crypto.Util.number import long_to_bytes
from Crypto.Util.Padding import pad, unpad


def split(data, block_size=AES.block_size):
    return [data[pos : pos + block_size] for pos in range(0, len(data), block_size)]


def encrypt(k1, k2, msg):
    ptxt = pad(msg.encode(), AES.block_size)
    n = long_to_bytes(len(ptxt) // AES.block_size, AES.block_size)
    v = get_random_bytes(AES.block_size)

    print(" ORIGINAL", " ".join(b.hex() for b in split(ptxt)[:4]), "...")

    ctxt = AES.new(k1, AES.MODE_CBC, iv=v).encrypt(ptxt)
    ctxt_blocks = split(ctxt)

    ptxt_blocks = split(msg.encode()) + [n]
    tag_blocks = [HMAC.new(k2, block, SHA256).digest() for block in ptxt_blocks]

    return (n, v, ctxt_blocks, tag_blocks)


def decrypt(k1, k2, n, v, c, t):
    # step 1
    ctxt = b"".join(c)
    ptxt = AES.new(k1, AES.MODE_CBC, v).decrypt(ctxt)
    ptxt = unpad(ptxt, AES.block_size)

    print("DECRYPTED", " ".join(b.hex() for b in split(ptxt)[:4]), "...")

    # step 2
    if t.pop() != HMAC.new(k2, n, SHA256).digest():
        raise ValueError("Invalid tag for n")

    # step 3
    for idx, (block, tag) in enumerate(zip(split(ptxt), t)):
        if tag != HMAC.new(k2, block, SHA256).digest():
            raise ValueError(f"Invalid tag for block {idx}")

    return ptxt.decode()


if __name__ == "__main__":
    k1 = b"\x00" * 16
    k2 = b"\x01" * 16

    msg = """
    Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod
    tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam,
    quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo
    consequat.  Duis aute irure dolor in reprehenderit in voluptate velit esse
    cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat
    non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.
    """.strip()

    n, v, c, t = encrypt(k1, k2, msg)
    new_c = (c[0], c[2], c[1], *c[3:])  # swap blocks 1 and 2
    new_t = (t[0], t[2], t[1], *t[3:])  # swap tags 1 and 2

    try:
        new_msg = decrypt(k1, k2, n, v, new_c, list(new_t))
        print("Decryption succeeded (this should not happen!)")
        print(f"Decrypted message: {new_msg}")
    except ValueError as e:
        print(f"Decryption failed: {e}")
