#include <stdio.h>
#include <string.h>

int main(int argc, char **argv)
{
    /* A is in front of t. B is behind t */
    struct
    {
        char A;
        char t[5];
        char B;
    } m;
    char *text;

    printf("&A = %p\n", (void *)&m.A);
    printf("&t = %p\n", (void *)&m.t);
    printf("&B = %p\n", (void *)&m.B);
    printf("&text = %p\n", (void *)&text);

    text = m.t; // text are now m.t.

    strcpy(text, argv[1]); /* (L1) copy the 1st argument into array "text" */
    printf("the string is: %s\n", text);
    m.A = 'A';
    m.B = 'B';
    printf("the string is: %s\n", text);
}
