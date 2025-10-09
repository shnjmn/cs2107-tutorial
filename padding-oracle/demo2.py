from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad


class PaddingOracle:
    def __init__(self):
        self.key = get_random_bytes(AES.key_size[0])

    def encrypt(self, plaintext):
        iv = get_random_bytes(AES.block_size)
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        ctext = cipher.encrypt(pad(plaintext, AES.block_size))
        return iv + ctext

    def decrypt(self, iv, ciphertext):
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        ptext = cipher.decrypt(ciphertext)
        try:
            unpad(ptext, AES.block_size)
            return True
        except ValueError:
            return False


def find_padding_length_linear(o: PaddingOracle, v: bytes, c: bytes) -> int:
    v = bytearray(v)

    for i in range(16):
        v[i] ^= 0xFF
        if not o.decrypt(v, c):
            return 16 - i


def find_padding_length(o: PaddingOracle, v: bytes, c: bytes) -> int:
    v = bytearray(v)

    imin, imax = 0, 15
    while imin < imax:
        i = (imin + imax) // 2
        v[i] ^= 0xFF
        if o.decrypt(v, c):
            imin = i + 1
        else:
            v[i] ^= 0xFF  # Recover original byte
            imax = i

    return 16 - imin


if __name__ == "__main__":
    oracle = PaddingOracle()

    for length in range(1, 17):
        msg = get_random_bytes(length)
        exp = len(pad(msg, AES.block_size)) - len(msg)

        print("Message length:", len(msg), "\t", "Padding length:", exp)

        ctxt = oracle.encrypt(msg)
        c = ctxt[-16:]
        v = ctxt[:16][-16:]
        assert len(c) == 16
        assert len(v) == 16

        got = find_padding_length(oracle, v, c)
        assert exp == got, (exp, got)
