def prix_cource(compteur,heure ):
    if heure>23 or heure<0 or compteur<0:
        return "Erreur"
    elif heure>=20 or heure<6:
        A_payer = compteur * 1.5
        return A_payer
    else :
        return compteur
print( prix_cource(10,5))

