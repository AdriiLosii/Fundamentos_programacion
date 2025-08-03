palabras = ["a","Pepe","Baltasar","en","de"]
preposiciones = ["a","ante","bajo","contra","de","en"]
nombres = ["pepe","baltasar","miguel","pablo"]

lps = [x for x in palabras if len(x) > 0]
print(lps)
print([x for x in lps if x.lower() in preposiciones], end=' ')
print()
print([x for x in lps if x.lower() in nombres], end=' ')
