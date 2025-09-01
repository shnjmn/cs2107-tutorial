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
        return iv, ctext

    def decrypt(self, iv, ciphertext):
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        ptext = cipher.decrypt(ciphertext)
        try:
            unpad(ptext, AES.block_size)
            # For a padding oracle, the return value here should be `True`
            # instead of the recovered plaintext. The plaintext is returned here
            # only for demonstration purposes.
            return ptext
        except ValueError:
            return False


def xor(a: bytearray, b: bytearray):
    assert len(a) == len(b)
    return bytearray(x ^ y for x, y in zip(a, b))


if __name__ == "__main__":
    oracle = PaddingOracle()

    msg = bytearray([0xF0 + i for i in range(AES.block_size - 1)])
    msg[-1] = 0x03
    msg[-2] = 0x03
    print(msg.hex(), "  [DEBUG] plaintext")

    v, c = oracle.encrypt(msg)
    print(v.hex(), "iv")
    print(c.hex(), "ciphertext")

    print("=== [[[ Attempt 1 ]]] ===")
    mask = bytearray(16)
    for t in range(256):
        mask[-1] = t
        new_iv = xor(v, mask)
        if d := oracle.decrypt(new_iv, c):
            print(d.hex(), "[DEBUG] decrypted block when t = {:02x}".format(t))

    print("=== [[[ Attempt 2 ]]] ===")
    mask[-2] = 0xFF  # Scramble second-to-last byte
    for t in range(256):
        mask[-1] = t
        new_iv = xor(v, mask)
        if d := oracle.decrypt(new_iv, c):
            print(d.hex(), "[DEBUG] decrypted block when t = {:02x}".format(t))


# f0f1f2f3f4f5f6f7f8f9fafbfc0303   [DEBUG] plaintext
# 4cfe3c7820deacb30d67bc9ea94f6615 iv
# 177abd7479e91db3b8c43c5673d29285 ciphertext
# === [[[ Attempt 1 ]]] ===
# f0f1f2f3f4f5f6f7f8f9fafbfc030301 [DEBUG] decrypted block when t = 00
# f0f1f2f3f4f5f6f7f8f9fafbfc030303 [DEBUG] decrypted block when t = 02
# === [[[ Attempt 2 ]]] ===
# f0f1f2f3f4f5f6f7f8f9fafbfc03fc01 [DEBUG] decrypted block when t = 00
