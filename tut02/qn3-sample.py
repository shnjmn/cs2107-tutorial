from datetime import datetime
from enum import Enum
from random import choice, random, seed, shuffle, randint
from Crypto.Cipher import AES
from rich import print
from os import urandom

seed(urandom(64))


class Instruction(Enum):
    BUY = "buy"
    SELL = "sell"
    SELL_EVERYTHING = "sell_everything"
    HOLD_AND_SEE = "hold_and_see"

    def __call__(self, date: datetime) -> str:
        """Construct a formatted instruction string."""
        return f"{self.value}:{date.strftime('%d/%m/%y')}"


def block_ellipsis(bitstring: bytes) -> str:
    hexs = []

    for i in range(0, len(bitstring), AES.block_size):
        block = bitstring[i : i + AES.block_size].hex()
        hexs.append("{}...{}".format(block[:10], block[-10:]))

    return " : ".join(hexs)


messages = []
for _ in range(14):
    iv = randint(1, 3)
    instruction = choice([Instruction.HOLD_AND_SEE, Instruction.SELL_EVERYTHING])
    date = datetime.now().replace(day=randint(1, 28), month=8)
    messages.append((iv, instruction(date)))


messages = [
    (0, "sell:01/08/25"),
    (1, "sell_everything:01/08/25"),
    (0, "sell_everything:02/08/25"),
    (0, "buy:03/08/25"),
    (1, "buy:03/08/25"),
    (0, "hold_and_see:04/08/25"),
    (1, "sell_everything:04/08/25"),
    (2, "buy:04/08/25"),
    (0, "sell_everything:05/08/25"),
    (0, "sell:06/08/25"),
    (1, "buy:06/08/25"),
    (0, "sell_everything:07/08/25"),
    (0, "sell:08/08/25"),
    (0, "sell_everything:09/08/25"),
]


key = bytearray(16)
for iv, ptxt in messages:
    cipher = AES.new(key, AES.MODE_CBC, iv.to_bytes(16, "big"))
    ptxt = ptxt.ljust(
        (len(ptxt) + AES.block_size - 1) // AES.block_size * AES.block_size, "\x00"
    )
    ctxt = cipher.encrypt(ptxt.encode())
    print(
        f"\\texttt{{{ptxt.replace('_', '\\_')}}} & ${iv}$ & \\texttt{{{block_ellipsis(ctxt)}}} \\\\"
    )

print()

for iv, ptxt in messages:
    cipher = AES.new(
        key, AES.MODE_CTR, nonce=bytearray(8), initial_value=(iv + 1).to_bytes(8, "big")
    )
    ctxt = cipher.encrypt(ptxt.encode())
    print(
        f"\\texttt{{{ptxt.replace('_', '\\_')}}} & ${iv}$ & \\texttt{{{(ctxt.hex())}}} \\\\"
    )
