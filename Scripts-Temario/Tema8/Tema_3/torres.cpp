#include <stdio.h>
using namespace std;
int main()
{
int n, i, j;
    do {
        printf("Introduce la altura: un entero entre 1 y 23: ");
        scanf("%d",&n);
    } while ( n < 0 || n > 23 );
    for(i=2; i<=n; i++) 
    {
        for (j=1; j<=n-i; j++) 
            printf(" ");
        for (j=1; j<=i; j++) 
            printf("#");
        printf("\n");
    }
return 0;
}

