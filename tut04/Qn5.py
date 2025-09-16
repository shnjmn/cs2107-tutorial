from Crypto.Cipher import AES
from Crypto.Hash import SHA256


class Mac:

    def __init__(self, key: bytes):
        self.key = key

    def gen(self, msg: bytes) -> tuple[bytes, bytes]:
        cipher = AES.new(self.key, AES.MODE_CTR)
        tag = cipher.encrypt(SHA256.new(msg).digest())
        return cipher.nonce, tag

    def vrf(self, mac: tuple[bytes, bytes], msg: bytes) -> bool:
        cipher = AES.new(self.key, AES.MODE_CTR, nonce=mac[0])
        tag = cipher.encrypt(SHA256.new(msg).digest())
        return sum(a ^ b for a, b in zip(mac[1], tag)) == 0


if __name__ == "__main__":
    import os
    from hashlib import sha256

    from rich import print

    key = os.urandom(16)
    mac = Mac(key)

    m1 = b"Lorem Ipsum is simply dummy text of the printing and typesetting industry."
    m2 = b"It has been the industry's standard dummy text ever since the 1500s."

    tag1 = mac.gen(m1)
    iv, c1 = tag1

    print("  m1:", m1)
    print("tag1:", iv.hex(), c1.hex())
    print(f"{mac.vrf(tag1, m1) = }")
    print("")

    h1 = sha256(m1).digest()
    h2 = sha256(m2).digest()
    c2 = bytes(a ^ b ^ c for a, b, c in zip(c1, h1, h2))
    tag2 = (iv, c2)

    print("  m2:", m2)
    print("tag2:", iv.hex(), c2.hex())
    print(f"{mac.vrf(tag2, m2) = }")
    print(f"{mac.vrf(tag2, m2) = }")
