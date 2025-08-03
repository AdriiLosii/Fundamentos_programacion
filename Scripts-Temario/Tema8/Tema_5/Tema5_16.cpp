 #include <iostream>
#include<cmath>
using namespace std;
double cuota(double,double,int);
void muestra_tabla(double matriz[][4],int);
/*Numero máximo de anyos para amortizar el prestamo*/
const int AMAX=40;
/*definimos un tamaño máximo de la matriz de AMAX años por 12 mensualidades*/
/*añadimos uno más ya que comenzamos los plazos en 1*/ 
const int TMAX=AMAX*12+1;

int main() 
{
    
  double capital_inicial, interes_anual, interes_mens;
  int nanyos, plazos_pendientes, plazo;  
  double amort[TMAX][4];
  
  cout<<"Capital Inicial del prestamo: ";
  cin>>capital_inicial;
  cout<<"Interes anual: ";
  cin>>interes_anual;
  do {
    cout<<"Numero de anyos: ";
    cin>>nanyos;
  } while(nanyos<1||nanyos>AMAX);

  interes_mens=interes_anual/100/12;
    //primera fila ---> plazo=1
  plazos_pendientes=nanyos*12;
  amort[1][0]=capital_inicial;
  amort[1][2]=capital_inicial*interes_mens;
  amort[1][3]=cuota(capital_inicial,interes_mens,plazos_pendientes);
  amort[1][1]=amort[1][3]-amort[1][2];

 //siguientes filas
  for (int plazo=2; plazo<=nanyos*12; plazo++) 
  {
    amort[plazo][0]=amort[plazo-1][0]-amort[plazo-1][1];
    plazos_pendientes--;
    amort[plazo][2]=amort[plazo][0]*interes_mens;
    amort[plazo][3]=cuota(amort[plazo][0],interes_mens,plazos_pendientes);
    amort[plazo][1]=amort[plazo][3]-amort[plazo][2];
  }
  //muestra tabla de cuotas resultante
  muestra_tabla(amort,nanyos*12);
  system("PAUSE");
}//fin del main

double cuota(double capital, double interesm, int nplazos) 
{
  return capital*interesm*pow(1.0+interesm,nplazos)/(pow(1.0+interesm,nplazos)-1);
}

void muestra_tabla(double matriz[][4], int nfilas)
{
  cout<<"TABLA DE AMORTIZACIONES DEL PRESTAMO"<<endl;
cout<<"PLAZO\tCAPITAL PENDIENTE\tAMORTIZACION\tINTERESES\tCUOTA"<<endl<<endl;
  for (int i=1;i<=nfilas;i++) 
  {
    cout<<"Plazo "<< i <<" -> ";
    for(int j=0; j<4; j++) cout<< matriz[i][j]<<"\t\t";
    cout<<endl;
  }
}

