#Qestion 1  

x=float(input('entrey votre nombre:'))

if x % 2:
    print('impair')
else:
    print('pair')

#Qestion 2   17=mineur 18=majeur 19=majeur

#Qestion 3
note = 16

if note>=10 :
    print('passable')
elif note>=14:
    print('bien')
else:
    print('non admis')
# if we change the ordre the condition does not work 

#Qestion 4
print(note>=0 and note<=20)
print(note<0 or note >20)
