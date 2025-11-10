#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main()
{
    int uid = getuid();
    int euid = geteuid();

    printf("uid = %d, euid = %d\n", uid, euid);

    int fd = open("/etc/shadow", O_RDONLY);
    if (fd == -1)
    {
        perror("open /etc/shadow");
    }
    else
    {
        printf("Opened /etc/shadow successfully with fd %d\n", fd);
        close(fd);
    }

    return 0;
}
