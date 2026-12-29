prix = float(input('entrer le prix au compteur:'))
heure = int(input('entrer heure:'))

if heure>23 or heure<0 or prix < 0:
    print('Erreur')
elif heure >= 20 or heure < 6 :
        A_payer = prix * 1.5
        print(f"A payer:{( prix * 1.5):.2f} " )
else:
    print(f"A payer:{prix:.2f} " )