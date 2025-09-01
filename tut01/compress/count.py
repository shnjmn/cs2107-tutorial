from collections import Counter, defaultdict

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages

plt.rcParams["font.family"] = "Roboto"
plt.rcParams["font.size"] = 8


def count_bytes(filename):
    with open(filename, "rb") as fp:
        count = Counter(fp.read())
    return count


data = {
    fn: count_bytes(fn)
    for fn in (
        "plaintext.txt",
        "plaintext.txt.gz",
        "ciphertext.bin",
        "ciphertext.bin.gz",
    )
}


df = pd.DataFrame(data=data).fillna(0).astype(int).sort_index()
entropy = defaultdict(float)

for col in df.columns:
    df[col] = df[col] / df[col].sum()
    for freq in df[col]:
        if freq > 0:
            entropy[col] -= freq * np.log2(freq)

print(entropy)


fig, ax = plt.subplots(figsize=(16 * 0.4, 9 * 0.4))
for col in df.columns:

    ax.plot(df.index, df[col], label="{} (H={:.4f})".format(repr(col), entropy[col]))


def draw(col, ax):
    ax.plot(df.index, df[col])
    ax.set_title(
        "Distribution of Bytes in {} (Byte Entropy = {:.4f})".format(
            repr(col), entropy[col]
        )
    )

    # Format x-axis
    ax.set_xticks(range(0, 257, 32))
    ax.set_xlim(0, 255)
    ax.set_xticklabels(range(0, 257, 32))

    # Format y-axis
    ax.set_ylim(0, max(max(df[col]), 1 / 128))
    ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0, decimals=1))

    # Add a horizontal line at 1/256
    ax.axhline(1 / 256, color="red", linestyle="--", linewidth=1)
    ax.text(df.index[-1], 1 / 256, "1/256", color="red", va="bottom", ha="right")


scale = 0.4

with PdfPages("output.pdf") as pdf:
    for page in (
        ("plaintext.txt", "plaintext.txt.gz"),
        ("ciphertext.bin", "ciphertext.bin.gz"),
    ):
        fig, axes = plt.subplots(len(page), 1, figsize=(16 * scale, 9 * scale))

        for col, ax in zip(page, axes):
            draw(col, ax)

        fig.tight_layout()
        pdf.savefig(fig)
        plt.close(fig)
