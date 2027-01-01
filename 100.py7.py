import random
number=int(input('Digite um número entre 0 e 10,incluindo as extremidades, '))
x=random.randint(0,10)
if number==x:
    print('CONGRATULATIONS,YOU WIN')
else:
    print('YOU LOSS,TRY AGAIN')
print(f'O número sorteado foi {x}')
