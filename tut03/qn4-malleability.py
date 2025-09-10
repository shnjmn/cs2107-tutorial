from os import urandom
from random import randint, seed

from Crypto.Cipher import AES
from Crypto.Util.strxor import strxor

seed(urandom(64))
key = urandom(16)
nonce = urandom(8)

ptxt = "U{:05d} gives U{:05d} $1000 dollars".format(
    randint(0, 99999), randint(0, 99999)
)
ctxt = AES.new(key, AES.MODE_CTR, nonce=nonce).encrypt(ptxt.encode())

mask = strxor(
    b"Uxxxxx gives Uxxxxx $1000 dollars",
    b"Uxxxxx gives Uxxxxx $9999 dollars",
)
new_ctxt = strxor(ctxt, mask)

dec = AES.new(key, AES.MODE_CTR, nonce=nonce).decrypt(new_ctxt)


print(ptxt.encode().hex(), "ptxt", sep="\t")
print(ctxt.hex(), "ctxt", sep="\t")
print(mask.hex(), "mask", sep="\t")
print(new_ctxt.hex(), "new_ctxt", sep="\t")
print(dec, "dec", sep="\t")
