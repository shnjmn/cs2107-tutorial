from Crypto.Cipher import AES
from Crypto.Hash import SHA1
from Crypto.Util.Padding import pad, unpad


class PRNG:
    def __init__(self, seed):
        self.state = seed

    def __call__(self):
        self.state = SHA1.new(self.state).digest()
        return self.state


def bob(msg):
    prng = PRNG(bytearray(160 // 8))
    v = prng()[:16]
    k = prng()[:16]
    ptext = pad(msg.encode(), AES.block_size)
    ciphertext = AES.new(k, AES.MODE_CBC, iv=v).encrypt(ptext)
    return v + ciphertext


def attack(ctext):
    prng = PRNG(bytearray(160 // 8))
    v = prng()[:16]
    k = prng()[:16]
    rtext = AES.new(k, AES.MODE_CBC, iv=v).decrypt(ctext[16:])
    rtext = unpad(rtext, AES.block_size).decode()
    return rtext


if __name__ == "__main__":
    ptext = """
    Cryptographic hash is "cryptographically pseudorandom", but not "truly random".
    """.strip()

    ctext = bob(ptext)
    rtext = attack(ctext)

    print(rtext)
    assert ptext == rtext
