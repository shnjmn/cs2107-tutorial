from os import urandom
from secrets import randbelow

from Crypto.Cipher import AES
from Crypto.Util.strxor import strxor
from rich import print

# Setup
key = urandom(16)
nonce = urandom(8)
ptext = "U{:05d} gives U{:05d} $1000 dollars".format(randbelow(99999), randbelow(99999))
ctext = AES.new(key, AES.MODE_CTR, nonce=nonce).encrypt(ptext.encode())

print("{:66s}".format(ptext), "# Original plaintext")
print(ctext.hex(), "# Original ciphertext")

# Attacker changes $1000 to $9999
mask = strxor(
    b"Uxxxxx gives Uxxxxx $1000 dollars",
    b"Uxxxxx gives Uxxxxx $9999 dollars",
)
print(mask.hex().replace("00", ".."), "# Mask")

new_ctxt = strxor(ctext, mask)
print(new_ctxt.hex(), "# New ciphertext")

dec = AES.new(key, AES.MODE_CTR, nonce=nonce).decrypt(new_ctxt)
print("{:66s}".format(dec.decode()), "# Recovered plaintext")
