#include<iostream>
using namespace std;
int cuadrado ( int );
int cubo ( int );
int x = 2;  										// x variable global 
int main() 
{
  int y = 5;   										// y variable local en main  
  cout <<"x= "<< x<<endl; 
  cout <<"y= "<< y<<endl; 
  for (int y=1;y<=10;y++)							//y variable local al for 1..10
     cout<<y <<'\t'; 
  cout <<"y= "<< y<<endl;							//Imprime 5 
  cout <<"cuadrado de y= "<< cuadrado( y )<<endl;  //Imprime 25
  cout <<"cubo de x= "<< cubo( x )<<endl;			//Imprime 8
  system("pause");
  return 0;
}
int cuadrado ( int x ) 
{
  // x es local,!=x global  
  return x*x; 
}
int cubo( int y ) 
{
  //y local, distinta de las del main
  return y*y*y; 
}

