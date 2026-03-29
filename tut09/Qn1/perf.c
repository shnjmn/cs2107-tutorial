#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>

int main(int argc, char *argv[])
{
    struct rusage usage;
    pid_t pid;

    for (int i = 0; i < 0xff; i++)
    {
        if ((pid = fork()) == 0)
        {
            execv(argv[1], &argv[1]);
            perror("exec");
            exit(1);
        }

        while (wait(NULL) > 0)
            ;
    }

    getrusage(RUSAGE_CHILDREN, &usage);
    fprintf(stderr, "usr %ld.%06ld sec   ", usage.ru_utime.tv_sec, usage.ru_utime.tv_usec);
    fprintf(stderr, "sys %ld.%06ld sec\n", usage.ru_stime.tv_sec, usage.ru_stime.tv_usec);
}
