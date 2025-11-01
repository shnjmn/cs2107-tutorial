#include <stdio.h>
#include <string.h>
#include <time.h>

int main()
{
    char buffer[10000];
    struct timespec start, end;

    clock_gettime(CLOCK_MONOTONIC, &start);
    for (int i = 0; i < 10000; i++)
    {
        memset(buffer, 0, sizeof(buffer));
    }
    clock_gettime(CLOCK_MONOTONIC, &end);

    long seconds = end.tv_sec - start.tv_sec;
    long nanoseconds = end.tv_nsec - start.tv_nsec;

    printf("Elapsed time: %ld.%09ld seconds\n", seconds, nanoseconds);
    return 0;
}
