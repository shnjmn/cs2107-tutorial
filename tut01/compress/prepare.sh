set -ex

curl https://en.wikipedia.org/wiki/Redundancy_\(information_theory\) -o plaintext.txt
gzip -k plaintext.txt
key=$(openssl rand -hex 16)
iv=$(openssl rand -hex 16)
openssl enc -aes-128-ctr -K "$key" -iv "$iv" -in plaintext.txt -out ciphertext.bin
gzip -k ciphertext.bin
ls -l plaintext.txt plaintext.txt.gz ciphertext.bin ciphertext.bin.gz
