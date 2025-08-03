# Pedir al usuario un texto
texto = input("Escribe una frase: ")

vocales = 0 # Contador de vocales halladas
# Recorrer letra a letra el texto
for letra in texto:
# Comprobar si es una vocal
# Es sencillo gracias al operador "in" ya visto para listas
# que también es aplicable a cadenas
    if letra in "aeiouAEIOUáéíóúÁÉÍÓÚüÜ":
        vocales = vocales + 1
print ("Tu frase tiene", len(texto), "letras")
print ("de las cuales", vocales, "son vocales.")
