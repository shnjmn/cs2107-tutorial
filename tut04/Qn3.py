#!/usr/bin/env python3
import multiprocessing as mp
import random
from os import urandom
from string import printable

from Crypto.Cipher import AES
from Crypto.Hash import SHA1
from Crypto.Util.Padding import pad, unpad

CHARSET = set(b for b in printable.encode())


class PRNG:
    def __init__(self, seed):
        random.seed(seed)
        self.state = random.randbytes(4)

    def __call__(self):
        self.state = SHA1.new(self.state).digest()
        return self.state


def bob(msg):
    prng = PRNG(urandom(SHA1.digest_size))
    x1 = prng()
    x2 = prng()
    v = x1[:16]
    k = x2[:16]
    m = msg.encode()
    ptext = pad(m, AES.block_size)
    ctext = AES.new(k, AES.MODE_CBC, iv=v).encrypt(ptext)

    print("x1:", x1.hex())
    print("x2:", x2.hex())
    print("m:", m)

    return v + ctext


def worker(smin, smax, v, c):
    for suffix in range(smin, smax):
        if suffix & 0xFFFF == 0:
            print(
                f"Process {mp.current_process().name} trying seed 0x{suffix:08x}...",
                flush=True,
            )

        x1 = v + suffix.to_bytes(4, "big")
        x2 = SHA1.new(x1).digest()
        k = x2[:16]
        rtext = AES.new(k, AES.MODE_CBC, iv=v).decrypt(c)
        try:
            rtext = unpad(rtext, AES.block_size)

            if all(b in CHARSET for b in rtext):
                print((x1.hex(), rtext), flush=True)
            else:
                print((x1.hex(), "<non-printable>"), flush=True)

        except (ValueError, UnicodeDecodeError):
            pass


def attack(ctext):
    v, c = ctext[:16], ctext[16:]

    workers = []
    for s in range(256):
        smin = s << 24
        smax = (s + 1) << 24
        p = mp.Process(target=worker, args=(smin, smax, v, c), name=f"w{s:02x}")
        workers.append(p)
        p.start()

    for p in workers:
        p.join()


if __name__ == "__main__":
    ptext = """
    Cryptographic hash is "cryptographically pseudorandom", but not "truly random".
    """.strip()

    ctext = bob(ptext)
    print("Starting attack...")

    attack(ctext)
