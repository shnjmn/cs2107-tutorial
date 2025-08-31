from itertools import product

ptxt = {
    "P_1": 0b00000000,
    "P_2": 0b11111111,
    "P_3": 0b00001111,
    "P_4": 0b11000011,
}

for x, y in product(ptxt.keys(), repeat=2):
    print(y, x, "{:08b}".format(ptxt[x] ^ ptxt[y]))
