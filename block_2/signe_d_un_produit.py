premier = int(input('entrer le premier nombre:'))
deuxième = int (input('entrer le deuxième nombre: '))

if premier<0 and deuxième>0 or premier>0 and deuxième<0 :
    print('Produit négatif')
elif premier>0 and deuxième>0 or premier<0 and deuxième<0 :
    print('Produit positif')
else:
    print('Produit nul ')