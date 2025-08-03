#include <iostream>
using namespace std;
int main() 
{
	int nota1, nota2, nota3, nota4;
	double media1, media2, cuatrimestre1, cuatrimestre2;
	bool aprobado1, aprobado2;
	const double limite = 4.5;
	cout << "Introduce la nota del primer parcial : "; cin >> nota1;
	cout << "Introduce la nota del segundo parcial: "; cin >> nota2;
	cout << "Introduce la nota del tercer parcial : "; cin >> nota3;
	cout << "Introduce la nota del cuarto parcial : "; cin >> nota4;
	media1 = (nota1+nota2+nota3+nota4)/4;
	cuatrimestre1 = (nota1+nota2)/2;
	cuatrimestre2 = (nota3+nota4)/2;
	media2 = (cuatrimestre1+cuatrimestre2)/2;
	cout << "Calculando tu media de la primera forma, tienes un " << media1 << endl;
	cout << "Calculando tu media de la segunda forma, tienes un " << media2 << endl;
	aprobado1 = (media1 >= limite);
	aprobado2 = (media2 >= limite);
	cout << "Ahora se muestra un 1 si has aprobado, o un 0 si no: " << endl;
	cout << "De la primera forma: " << aprobado1 << endl;
	cout << "De la segunda forma: " << aprobado2 << endl;
	system("pause");
	return 0;
}

