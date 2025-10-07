from Crypto.Hash import HMAC, SHA256
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

source = "tux.bmp"


with open(source, "rb") as f:
    header = f.read(54)
    body = f.read()


with open("tux.ecb.bmp", "wb") as f:
    f.write(header)
    ciphertext = AES.new(b"\x00" * 16, AES.MODE_ECB).encrypt(pad(body, AES.block_size))
    f.write(ciphertext[: len(body)])


with open("tux.mac.bmp", "wb") as f:
    f.write(header)
    for pos in range(0, len(body), AES.block_size):
        block = body[pos : pos + AES.block_size]
        block = HMAC.new(b"\x00" * 16, block, SHA256).digest()[: AES.block_size]
        f.write(block)
