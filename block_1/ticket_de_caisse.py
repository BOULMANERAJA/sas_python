art=input('Article:')
prix=float(input('prix:'))
Qté=int(input('quantité:'))
Remi=int(input('remise:'))

total= prix*Qté
Remise=total*Remi/100
payer=total-Remise

print(f'total: {total:.2f}')
print(f'Remise: {Remise:.2f}')
print(f'payer: {payer:.2f}')

