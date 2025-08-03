temperaturas={"Vigo":20,"Ourense":18,"Pontevedra":17,"Coruña":21,"Lugo":26}

for k in dict.keys(temperaturas):
    print(str.format("{0}: {1}º",k,temperaturas[k]))
print('\n\n')
for k,v in dict.items(temperaturas):
    print("{0}: {1}º".format(k,v))
print('\n\n')
for v in dict.values(temperaturas):
    print("{0}º".format(v))
