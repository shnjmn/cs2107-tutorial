CFLAGS = -std=gnu99 -Wno-deprecated-declarations

main: main.o

clean:
	rm -f main *.o

exp1: main
	echo "BADINPUTBADINPUT" | ./main

exp2: main
	echo "01234567abcdefgh!" | ./main
