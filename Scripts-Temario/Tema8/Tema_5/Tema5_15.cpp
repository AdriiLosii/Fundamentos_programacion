#include <iostream>
using namespace std;
#define Max_fil 10
#define Max_col 10
void leer_matriz(int mat[][Max_col],int,int);
void mostrar_matriz (int mat[][Max_col],int,int);
void mult_matriz (int mat1[][Max_col],
   int mat2[][Max_col],int matmult[][Max_col],
   int,int,int);

int main () 
{
    // Declara las matrices a multiplicar m1, m2 y la matriz resultado mult
    int m1[Max_fil][Max_col], m2[Max_fil][Max_col], mult[Max_fil][Max_col];
    int num_fil_m1, num_col_m1;
    int num_fil_m2, num_col_m2;
    cout<<"Filas y columnas de la primera matriz: ";   // Pide  los elem de la 1ª matriz
    cin>>num_fil_m1;   cin>>num_col_m1;
    leer_matriz (m1,num_fil_m1,num_col_m1);
    cout<<"M1:" << endl;                               // Muestra la matriz leida
    mostrar_matriz (m1,num_fil_m1,num_col_m1);
    
    cout<<"Filas y columnas de la segunda matriz: ";   // Pide  los elem de la 2ª matriz
    cin>>num_fil_m2;   cin>>num_col_m2;
    leer_matriz (m2,num_fil_m2,num_col_m2);
    cout<<"M2:" << endl;                              // Muestra la matriz leida
    mostrar_matriz (m2,num_fil_m2,num_col_m2);
    cout<<"M1 * M2=   ";

 if (num_col_m1==num_fil_m2) 
 	{    /*Se pueden multiplicar si el num. de columnas de la 1ª es igual al de filas de la 2ª*/
        cout<<endl;
        mult_matriz (m1,m2,mult,num_fil_m1,num_col_m2,num_col_m1);
        mostrar_matriz (mult,num_fil_m1,num_col_m2);
        cout<<endl;
    }
	else
        cout<<"No se pueden multiplicar" << endl << endl;
    return 0;
} // fin de main
/*Lee los elementos de una matriz por filas y columnas*/
void leer_matriz(int mat[][Max_col], int numfil, int numcol) 
{
    int fila, columna;
    
    for (fila=0; fila<numfil; fila++)
        for (columna=0; columna<numcol; columna++) 
		{
            cout<<"M["<<fila<<"][" << columna << "]?  ";
            cin>>mat[fila][columna];
        }
} // fin de leer_matriz

/*Muestra los elementos de una matriz por filas y columnas*/
void mostrar_matriz (int mat[][Max_col], int numfil, int numcol) 
{
    int fila, columna;
    
    for (fila=0; fila<numfil; fila++) 
	{
        for (columna=0; columna<numcol; columna++)
        cout<<mat[fila][columna] << " ";
        cout<<endl;
    }
} // fin de mostrar_matriz
// Multiplica 2 matrices
void mult_matriz (int mat1[][Max_col],int mat2[][Max_col], int matmult[][Max_col], int num_fil_mult, int num_col_mult, int num_filcol) 
{
    int fila, columna, filcol;
/*Cada elemento de la matriz matmult es la suma de multiplicar cada elemento de cada "fila” de mat1 por cada elemento de cada columna de mat2*/
    for (fila=0; fila<num_fil_mult; fila++) 
        for (columna=0; columna<num_col_mult; columna++) 
		{
            matmult[fila][columna]=0;
            for (filcol=0; filcol<num_filcol; filcol++)
                matmult[fila][columna]+=mat1[fila][filcol]*mat2[filcol][columna];
        }
} // fin de mult_matriz

