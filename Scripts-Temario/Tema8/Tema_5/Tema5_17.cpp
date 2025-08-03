#include <iostream>
using namespace std;
// DECLARACIONES GLOBALES
const int TAM=10; // Tamanyo maximo
bool mirarColumnas(char tablero[][TAM],char ficha,int tam);
bool mirarDiagonal1(char tablero[][TAM],char ficha,int tam);
bool mirarDiagonal2(char tablero[][TAM],char ficha,int tam);
void inicializa(char tablero[][TAM],int tam);
void mostrarTablero(char tablero[][TAM], int tam);
void pedirJugada(char tablero[][TAM],int tam, int &c, int &f);
bool mirarFilas(char tablero[][TAM],char ficha,int tam);

int main()
{
  char tablero[TAM][TAM],ficha;
  int tam,c,f,cont=0;
  bool gana1=false,gana2=false;
  //pedir el tamanyo del tablero
  cout<<"Introduce tamano tablero"<<endl;
  do{
    cin>>tam;
  }while(tam<0||tam>TAM);
  //inicializar el tablero con espacios en blanco
  inicializa(tablero,tam);
  do{
    system("cls");
	//mostrar tablero
    mostrarTablero(tablero, tam);
    
    	//pedir jugada al jugador 1
    	cout<<"Jugador 1: ";
	    pedirJugada(tablero, tam, c, f);
	    //marcar casilla con X
	    cont++;
		tablero[c][f]='X';
	    ficha='X';
	    //mirar filas
	    //para cada fila
	    if(mirarFilas(tablero,ficha,tam)
	      ||mirarColumnas(tablero,ficha,tam)
	      ||mirarDiagonal1(tablero,ficha,tam)
	      ||mirarDiagonal2(tablero,ficha,tam))
	      gana1=true;
	    system("cls");
	    mostrarTablero(tablero,tam);
	if(cont<tam*tam)
    	{
	    if(!gana1)
		{    
	      cout<<"Jugador 2: ";
	      //pedir jugada al jugador 2
		  pedirJugada(tablero,tam,c,f);
	      cont++;
		  tablero[c][f]='O';
	      ficha='O';
	      //mirar filas
	      //para cada fila
	      if(mirarFilas(tablero,ficha,tam)
	        ||mirarColumnas(tablero,ficha,tam)
	        ||mirarDiagonal1(tablero,ficha,tam)
	        ||mirarDiagonal2(tablero,ficha,tam))
		    gana2=true;
	    }
	}   
  //mientras no gane ninguno
  }while(!gana1&&!gana2&&cont<tam*tam);
  mostrarTablero(tablero,tam);
  //informar del ganador
  if(gana1) 
  	printf("\nGana el jugador 1");
  else 
  if(gana2)
  	printf("\nGana el jugador 2");
	  else  
	  printf("\nEmpate!!!\n");  
  system("pause");
}

//mirar columnas
bool mirarColumnas(char tablero[][TAM],char ficha,int tam)
{
  bool gana=false;
  int conta;
  //para cada columna
  for (int j=0;j<tam;j++)
  {
 /*contar cuantas fichas iguales a ficha hay*/
    conta=0;
    for(int i=0;i<tam;i++) if(tablero[i][j]==ficha) conta++;
/*si hay tam gana el jugador que toque se devuelve true*/
    if(conta==tam) return true;
  }     
  return false;
}

//mirar diagonal 1
bool mirarDiagonal1(char tablero[][TAM],char ficha,int tam)
{
  bool gana=false;
  int conta=0;
  //recorrido de la diagonal principal
  for(int i=0;i<tam;i++) if(tablero[i][i]==ficha) conta++;
  /*si hay tam gana el jugador que toque se devuelve true*/
  if(conta==tam) return true;      
  return false;
}

//mirar diagonal 2
bool mirarDiagonal2(char tablero[][TAM],char ficha,int tam)
{
  bool gana=false;
  int conta=0;
  //recorrido diagonal secundaria
  for(int i=0;i<tam;i++)
   //i vale 0 1 2 3
  //ej: si tam es 5 tam-i-1 vale 4 3 2 1
    if(tablero[i][tam-i-1]==ficha) conta++;
  if(conta==tam) return true;            
  return false;
}
// FUNCIONES
//inicializa tablero con blancos
void inicializa(char tablero[][TAM],int tam)
{
  /*se recorre la matriz y se asigna espacios en blanco a cada elemento*/
  for(int i=0;i<tam;i++)
    for(int j=0;j<tam;j++)
      tablero[i][j]=' ';
}
//mostrar tablero
void mostrarTablero(char tablero[][TAM], int tam)
{
//fila superior de guiones
  for(int i=0;i<tam;i++) cout<<" -";
  cout<<endl;
//para cada fila
  for(int i=0;i<tam;i++)
	{
/*mostrar el lado izquierdo de la cuadricula y la ficha que contiene*/
    for(int j=0;j<tam;j++) cout<<'|'<<tablero[i][j];
//lado derecho de la ultima cuadricula
    cout<<'|'<<endl;
//lado inferior de las cuadriculas de la fila mostrada
    for(int j=0;j<tam;j++) cout<<" -";
    cout<<endl; 
	}  
}
//pedir jugada
void pedirJugada(char tablero[][TAM],int tam, int &c, int &f)
{
  do {
    //pedir coordenadas
    cin>>c>>f;
    //si no es valida se informa al usuario/a
    if (c<0||c>tam||f<0||f>tam||tablero[c][f]!=' ')
      cout<<"posicion no valida"<<endl<<"Otra posicion ";
    //mientras no esten en rango u ocupada
  } while(c<0||c>tam||f<0||f>tam||tablero[c][f]!=' ');
}
//mirar filas
bool mirarFilas(char tablero[][TAM],char ficha,int tam)
{
  bool gana=false;
  int conta;
  //para cada fila
  for(int i=0;i<tam;i++)
  {
    //contar cuantas fichas iguales a 'ficha' hay
    conta=0;
    for(int j=0;j<tam;j++) if(tablero[i][j]==ficha) conta++;
 //si hay tam gana el jugador que toque se devuelve true
    if(conta==tam) return true;
  }     
  return false;
}


