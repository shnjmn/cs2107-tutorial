#!/bin/bash

gcc main.c -o main.out

for i in {1..260}; do
	python3 -c "print('x' * $i)" | ./main.out
done | cat -n
