from Crypto.Cipher import AES
from Crypto.Hash import HMAC, SHA256
from Crypto.Random import get_random_bytes
from Crypto.Util.number import long_to_bytes, bytes_to_long
from Crypto.Util.Padding import pad, unpad


def split(data, block_size=AES.block_size):
    return [data[pos : pos + block_size] for pos in range(0, len(data), block_size)]


def encrypt(k1, k2, msg):
    ptxt = pad(msg, AES.block_size)
    n = long_to_bytes(len(ptxt) // AES.block_size, AES.block_size)
    v = get_random_bytes(AES.block_size)

    ctxt = AES.new(k1, AES.MODE_CBC, iv=v).encrypt(ptxt)
    ctxt_blocks = split(ctxt)

    ptxt_blocks = split(ptxt) + [n]
    tag_blocks = [HMAC.new(k2, block, SHA256).digest() for block in ptxt_blocks]

    return (n, v, ctxt_blocks, tag_blocks)


def decrypt(k1, k2, n, v, c, t):
    # step 1
    ctxt = b"".join(c)
    ptxt = AES.new(k1, AES.MODE_CBC, v).decrypt(ctxt)
    msg = unpad(ptxt, AES.block_size)

    # step 2
    # if t.pop() != HMAC.new(k2, n, SHA256).digest():
    #     raise ValueError("Invalid tag for n")

    # step 3
    for idx, (block, tag) in enumerate(zip(split(ptxt), t)):
        if tag != HMAC.new(k2, block, SHA256).digest():
            raise ValueError(f"Invalid tag for block {idx}")

    return msg


if __name__ == "__main__":
    k1 = b"\x00" * 16
    k2 = b"\x01" * 16

    for i in range(1024):
        msg = get_random_bytes(1020)

        # The attacker only conducts the attack if the second last block is
        # forms a valid padding.
        try:
            unpad(split(msg)[-2], AES.block_size)
        except ValueError:
            continue

        n, v, c, t = encrypt(k1, k2, msg)
        assert decrypt(k1, k2, n, v, c, t) == msg

        new_n = long_to_bytes(bytes_to_long(n) - 1, AES.block_size)
        new_c = c[:-1]
        new_t = t[:-1]

        try:
            new_msg = decrypt(k1, k2, new_n, v, new_c, new_t)
            print(f"Decryption succeeded for attempt {i}")
            print(" expected message length:", len(msg))
            print(
                "decrypted message length:",
                len(new_msg) if "new_msg" in locals() else "N/A",
            )
            break
        except ValueError as e:
            print(f"Decryption failed: {e}")
