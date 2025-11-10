all: prog_normal prog_setuid

prog_normal: main.c
	gcc -o prog_normal main.c

prog_setuid: main.c
	gcc -o prog_setuid main.c
	sudo chown root prog_setuid
	sudo chmod u+s prog_setuid
