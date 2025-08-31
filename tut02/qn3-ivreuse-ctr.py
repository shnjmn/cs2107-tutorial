import re
from rich import print
from collections import defaultdict

messages = [
    (
        0,
        "sell:01/08/25",
        bytes.fromhex("2b8790a2c04e014e0647326591"),
    ),
    (
        1,
        "sell_everything:01/08/25",
        bytes.fromhex("70edb6a23fd3d5f78151b6d118dc9942c7a4859b71646b16"),
    ),
    (
        0,
        "sell_everything:02/08/25",
        bytes.fromhex("2b8790a2a51b46044406693fcd89226033baf5fe589991a7"),
    ),
    (
        0,
        "buy:03/08/25",
        bytes.fromhex("3a9785f4ca4d1f510e502f62"),
    ),
    (
        1,
        "buy:03/08/25",
        bytes.fromhex("61fda3f450858ca2cb07f08c"),
    ),
    (
        0,
        "hold_and_see:04/08/25",
        bytes.fromhex("308d90aaa51f5e05690c78329ed7717533b0f5fc55"),
    ),
    (
        1,
        "sell_everything:04/08/25",
        bytes.fromhex("70edb6a23fd3d5f78151b6d118dc9942c7a1859b71646b16"),
    ),
    (
        2,
        "buy:04/08/25",
        bytes.fromhex("95e0d391797f7613cfd2bbca"),
    ),
    (
        0,
        "sell_everything:05/08/25",
        bytes.fromhex("2b8790a2a51b46044406693fcd89226033bdf5fe589991a7"),
    ),
    (
        0,
        "sell:06/08/25",
        bytes.fromhex("2b8790a2c04e064e0647326591"),
    ),
    (
        1,
        "buy:06/08/25",
        bytes.fromhex("61fda3f450808ca2cb07f08c"),
    ),
    (
        0,
        "sell_everything:07/08/25",
        bytes.fromhex("2b8790a2a51b46044406693fcd89226033bff5fe589991a7"),
    ),
    (
        0,
        "sell:08/08/25",
        bytes.fromhex("2b8790a2c04e084e0647326591"),
    ),
    (
        0,
        "sell_everything:09/08/25",
        bytes.fromhex("2b8790a2a51b46044406693fcd89226033b1f5fe589991a7"),
    ),
]


aes = defaultdict(set)
bsize = 16

revealed = {}

# for iv, msg, ctxt in messages:
#     msg_blocks = [msg[i : i + bsize] for i in range(0, len(msg), bsize)]
#     ctxt_blocks = [ctxt[i : i + bsize] for i in range(0, len(ctxt), bsize)]

#     for v, (mb, cb) in enumerate(zip(msg_blocks, ctxt_blocks), 1):
#         aes[iv + v].add((mb, cb))

# for ctr, samples in aes.items():
#     print("Counter block = {}".format(ctr.to_bytes(16, "big").hex()))
#     for mb, cb in sorted(samples):
#         mb = re.sub(r"\d", "?", mb)
#         print(f"  {mb:16s} -> {cb.hex()}")

#         if mb == "sell_everything:":
#             ks = bytearray(c ^ m for c, m in zip(cb, mb.encode()))
#             if ctr in revealed:
#                 assert revealed[ctr] == ks
#             revealed[ctr] = ks

# print(revealed)

# for ctr in revealed:
#     print(f"Counter {ctr}: {revealed[ctr].hex()}")
#     for mb, cb in sorted(aes[ctr]):
#         pb = bytearray(c ^ k for c, k in zip(cb, revealed[ctr]))
#         print(pb)
#         assert pb == mb.encode()


for iv, msg, ctxt in messages:
    msg = re.sub(r"\d", "?", msg)
    msg_blocks = [msg[i : i + bsize] for i in range(0, len(msg), bsize)]
    print(
        "${}$".format(iv),
        *("\\verb|{:16s}|".format(s) for s in (iv * [""] + msg_blocks)),
        sep=" & ",
        end="\\\\\n",
    )
