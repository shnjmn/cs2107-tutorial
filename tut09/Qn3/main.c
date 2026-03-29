#include <stdio.h>
#include <string.h>

#define FALSE 0
#define TRUE 1

void next_tag(char *str)
{
    static int tag = 0;
    strncpy(str, "cs2107", 8);
    tag++;
}

int main(int argc, char *argv[])
{
    struct
    {
        char str2[8];
        char str1[8];
        int valid;
    } v;

    v.valid = FALSE;

    next_tag(v.str1);
    gets(v.str2);
    if (strncmp(v.str1, v.str2, 8) == 0)
        v.valid = TRUE;
    printf("buffer1: str1(%s), str2(%s), valid(%d)\n", v.str1, v.str2, v.valid);
}
