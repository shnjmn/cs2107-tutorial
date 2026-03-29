#include <stdio.h>
#include <string.h>

int main()
{
    unsigned char a, total, secret; // Each of them is a 8-bit unsigned integer
    unsigned char str[256];         // str is an array of size 256
    a = 40;
    total = 0;
    secret = 11;

    printf("Enter your name: ");
    scanf("%255s", str); // Read in a string of at most 255 characters

    total = a + strlen(str);

    if (total < 40)
        printf("This is what the attacker wants to see: %d\n", secret);
    if (total >= 40)
        printf("The attacker doesn't want to see this line.\n");
}
