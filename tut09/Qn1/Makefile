
main: main.o
	gcc -Og -o $@ $^

main.fix : main.fix.o
	gcc -Og -o $@ $^

perf: perf.o
	gcc -Og -o $@ $^

test: main main.fix perf
	./perf main > /dev/null
	./perf main.fix > /dev/null
