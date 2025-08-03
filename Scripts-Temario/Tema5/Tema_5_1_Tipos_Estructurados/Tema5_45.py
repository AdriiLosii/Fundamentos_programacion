meses=['enero', 'febrero', 'marzo','abril','mayo','junio']

resultado=list(enumerate(meses))
print(resultado)

for i, meses in enumerate(meses,1):
    print(i,meses)