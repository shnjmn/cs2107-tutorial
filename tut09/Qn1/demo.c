#include <stdio.h>
#include <string.h>

void prev_func() {
  unsigned char key[16];
  unsigned char iv[16];

  fprintf(stderr, "key = %p\n", key);
  fprintf(stderr, "iv  = %p\n", iv);

  strncpy((char *)key, "0123456701234567", 16);
  strncpy((char *)iv, "abcdefghabcdefgh", 16);

  // do something with key
}

void next_func() {
  unsigned char arr[32];
  fprintf(stderr, "arr = %p\n", arr);
  for (int i = 0; i < 32; i++)
    printf("%c", arr[i]);
}

int main() {
  prev_func();
  next_func();
  return 0;
}
