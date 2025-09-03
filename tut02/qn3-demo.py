from datetime import datetime
from enum import Enum
from os import urandom
from random import choice, randint, seed

from Crypto.Cipher import AES

seed(urandom(64))
key = bytearray(16)


class Instruction(Enum):
    BUY = "buy"
    SELL = "sell"
    SELL_EVERYTHING = "sell_everything"
    HOLD_AND_SEE = "hold_and_see"

    def __call__(self, date: datetime) -> str:
        """Construct a formatted instruction string."""
        return f"{self.value}:{date.strftime('%d/%m/%y')}"


def _format_blocks(bitstring: bytes) -> str:
    return " : ".join(
        bitstring[i : i + AES.block_size].hex()
        for i in range(0, len(bitstring), AES.block_size)
    )


def sample_messages():
    messages = []
    for _ in range(14):
        iv = randint(0, 3)
        instruction = choice(list(Instruction))
        date = datetime.now().replace(day=randint(1, 28), month=8)
        messages.append((iv, instruction(date)))

    return messages


def demonstrate_cbc(messages):
    for iv, ptxt in messages:
        cipher = AES.new(key, AES.MODE_CBC, iv.to_bytes(16, "big"))
        ptxt_padded = ptxt.ljust(
            (len(ptxt) + AES.block_size - 1) // AES.block_size * AES.block_size, "\x00"
        )
        ctxt = cipher.encrypt(ptxt_padded.encode())
        print("{:24s}  {:d}  {:s}".format(ptxt, iv, _format_blocks(ctxt)))


def demonstrate_ctr(messages):
    for iv, ptxt in messages:
        cipher = AES.new(
            key,
            AES.MODE_CTR,
            nonce=bytearray(8),
            initial_value=(iv + 1).to_bytes(8, "big"),
        )
        ctxt = cipher.encrypt(ptxt.encode())
        print("{:24s}  {:d}  {:s}".format(ptxt, iv, _format_blocks(ctxt)))


MSG_LENGTH = [
    (0, "sell:01/08/25"),
    (0, "buy:03/08/25"),
    (1, "sell_everything:01/08/25"),
    (0, "hold_and_see:04/08/25"),
]

CBC_REUSE = [
    (1, "hold_and_see:25/09/25"),
    (1, "sell_everything:04/03/25"),
    (1, "sell_everything:05/04/25"),
    (1, "sell_everything:08/06/25"),
    (2, "hold_and_see:05/01/25"),
    (2, "hold_and_see:12/05/25"),
    (2, "hold_and_see:15/03/25"),
    (2, "hold_and_see:22/06/25"),
    (2, "hold_and_see:24/08/25"),
    (2, "sell_everything:14/02/25"),
    (2, "sell_everything:18/09/25"),
    (2, "sell_everything:19/10/25"),
    (3, "hold_and_see:23/11/25"),
    (3, "sell_everything:07/10/25"),
]


CTR_REUSE = [
    (3, "buy:03/08/25"),
    (3, "sell_everything:14/08/25"),
]

CTR_OVERLAP = [
    (0, "sell_everything:02/08/25"),
    (1, "hold_and_see:08/08/25"),
]


if __name__ == "__main__":
    print("=" * 60)
    print("Part (a): CBC Mode")
    print("=" * 60)

    print()
    print("## Ciphertext length")
    print()
    demonstrate_cbc(MSG_LENGTH)

    print()
    print("## IV reuse")
    print()
    demonstrate_cbc(CBC_REUSE)

    print()
    print("=" * 60)
    print("Part (b): CTR Mode")
    print("=" * 60)

    print()
    print("## Ciphertext length")
    print()
    demonstrate_ctr(MSG_LENGTH)

    print()
    print("## IV reuse")
    print()
    demonstrate_ctr(CTR_REUSE)

    print()
    print("## Counter overlap")
    print()
    demonstrate_ctr(CTR_OVERLAP)
