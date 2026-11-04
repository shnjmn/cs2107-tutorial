SHELL = /bin/bash
CFLAGS = -Og -Wno-unused-result

main.o: main.c

test: main
	for i in {1..260}; do \
		python3 -c "print('x' * $$i)" | ./main; \
	done | cat -n

clean:
	rm -f main *.o
