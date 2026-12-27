# c — pointers malloc free stdio stdlib gcc Makefile

- Category: Compile_Security_Android_Cpp_CSharp
- Library ID: /websites/frama-c_html
- Source: Context7 MCP

### Modify Makefile to compile kernel with gcc -save-temps

Source: https://frama-c.com/html/fc-discuss/2012-April/msg00014.html

Change the CC line in the kernel Makefile to add the -save-temps option, producing *.i and *.s files for Frama-C analysis.

```makefile
CC              = $(CROSS_COMPILE)gcc -save-temps
```

--------------------------------

### Buffer overflow detection with FRAMA_C_MALLOC_INDIVIDUAL

Source: https://frama-c.com/html/fc-discuss/2011-May/msg00036.html

Defines FRAMA_C_MALLOC_INDIVIDUAL and includes share/malloc.c to model malloc() for detecting out-of-bounds writes. The example writes p[4] on a 3-element allocation, and running frama-c -val test_m.c produces a warning with assert \valid(p+4). The malloc.c file is located in share/ of the source distribution, or in /usr/share/frama-c or /usr/local/share/frama-c depending on installation.

```c
#define FRAMA_C_MALLOC_INDIVIDUAL

#include "share/malloc.c"

main()
{
  /* out of bounds */
  int *p = malloc(3 * sizeof(int));
  p[4] = 3;
}
```

```shell
frama-c -val test_m.c
...
test_m.c:9:[kernel] warning: out of bounds write. assert \valid(p+4);
```

--------------------------------

### Frama-C-discuss mailing list archives > [Frama-c-discuss] Tutorial for using Frama C

Source: https://frama-c.com/html/fc-discuss/2011-May/msg00036.html

I should explain that Frama-C's value analysis was designed initially to be useful for the verification of critical, low-level embedded code. It does not focus on giving a meaning to standard functions because these standard functions are not used in this kind of code. Functions malloc() and free() are only supported in an experimental fashion.

There are different modelizations of malloc() provided. None is perfect; this is why there are so many of them.

For buffer overflows in malloc'ed blocks, you can use the FRAMA_C_MALLOC_INDIVIDUAL modelization:

#define FRAMA_C_MALLOC_INDIVIDUAL

#include "share/malloc.c"

main()
{
  /* out of bounds */
  int *p = malloc(3 * sizeof(int));
  p[4] = 3;
}

frama-c -val test_m.c
...
test_m.c:9:[kernel] warning: out of bounds write. assert \valid(p+4);

In this log message, "assert" indicates a dangerous construct in the source code. The analyzer cannot guarantee that p+4 is valid at this line, and (p+4) SHOULD be valid. In fact, the analyzer is sure that p+4 is not valid, because it says that the executions ends here with this error.

The file malloc.c that is included in the test file's first line is the file provided in direction share/ of the soure distribution. This file may have been installed in /usr/share/frama-c for instance if you are using a Linux distribution package. If you compiled yourself on Unix, it is in /usr/local/share/frama-c.

--------------------------------

### C function matallocd with ACSL annotations

Source: https://frama-c.com/html/fc-discuss/2010-April/msg00087.html

Allocates a 2D double array using two pointers. Includes a requires clause and an assert about valid range. The original lemma is false for m=n=1, and the function may be unprovable due to pointer aliasing or missing axioms for shift(ppd,0).

```C
#include <limits.h>

#define SZDBL (sizeof(double))

/*@
requires m>0 && n>0 && m*n*SZDBL<LONG_MAX;
*/
double **matallocd(int m, int n){
  double *pd, **ppd;    ppd= (double **)malloc(m*sizeof(double *));
  pd= (double *)malloc(m*n*SZDBL);
  ppd[0]=pd;
  /*@ assert \valid_range(ppd[0],0,n-1); */
}
```

--------------------------------

### C program using malloc to verify with Frama-C

Source: https://frama-c.com/html/fc-discuss/2018-June/msg00003.html

A simple C program that allocates memory with malloc and writes to the allocated pointer and a stack array. The author notes that EVA can verify the write is in-bounds if malloc returning NULL is guarded against, and suggests using a custom malloc spec without the NULL case for embedded code where malloc never returns NULL.

```C
#include <stdlib.h>

int main(void)
{
  char *p = malloc(2);
  char s[2];
  p[0] = 0;
  s[0] = 0;
  return 0;
}
```
