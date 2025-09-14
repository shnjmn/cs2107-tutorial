import datetime
import random
from time import sleep, time

from Crypto.Cipher import AES
from Crypto.Hash import SHA1
from Crypto.Util.Padding import pad, unpad


class PRNG:
    def __init__(self, seed):
        random.seed(seed)
        self.state = random.randbytes(4)

    def __call__(self):
        self.state = SHA1.new(self.state).digest()
        return self.state


def bob(msg):
    prng = PRNG(int(time()))
    v = prng()[:16]
    k = prng()[:16]
    ptext = pad(msg.encode(), AES.block_size)
    ciphertext = AES.new(k, AES.MODE_CBC, iv=v).encrypt(ptext)
    return v + ciphertext


def attack(ctext):
    v, c = ctext[:16], ctext[16:]

    tmax = datetime.datetime.now()
    tmin = tmax - datetime.timedelta(hours=1)
    tmax = int(tmax.timestamp())
    tmin = int(tmin.timestamp())

    for s in range(tmin, tmax):
        prng = PRNG(s)
        guess_v = prng()[:16]

        if guess_v != v:
            continue

        guess_k = prng()[:16]
        rtext = AES.new(guess_k, AES.MODE_CBC, iv=guess_v).decrypt(c)
        try:
            return unpad(rtext, AES.block_size).decode()
        except (ValueError, UnicodeDecodeError):
            pass


if __name__ == "__main__":
    ptext = """
    Cryptographic hash is "cryptographically pseudorandom", but not "truly random".
    """.strip()

    ctext = bob(ptext)
    sleep(3)  # simulate time gap
    rtext = attack(ctext)

    print(rtext)
    assert ptext == rtext
