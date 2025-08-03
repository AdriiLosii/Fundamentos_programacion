# Frecuencias de palabras
texto = str.lower(str.strip(input("Dame un texto: ")))
palabras = str.split(texto)
frecs = {}
palabras.sort()
for palabra in palabras:
    if palabra not in frecs:
        frecs[palabra] = 1
    else:
        frecs[palabra] += 1
print(frecs)
