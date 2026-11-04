#include <stdio.h>
#include <string.h>

void prev_func() {
  unsigned char key[16];
  fprintf(stderr, "key = %p\n", key);
  strncpy((char *)key, "0123456789abcdef", 16);

  // do something with key
}

void next_func() {
  unsigned char arr[16];
  fprintf(stderr, "arr = %p\n", arr);
  for (int i = 0; i < 16; i++)
    printf("%c", arr[i]);
}

int main() {
  prev_func();
  next_func();
  return 0;
}
