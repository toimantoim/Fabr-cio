import random
stuffs=input('Choice between,ROCK,SCISSORS and PAPER, ')
list=['ROCK','SCISSORS','PAPER']
computer=random.choice(list)
if stuffs==computer:
    print('DRAW')
else:
    if (stuffs=='ROCK' and computer=='SCISSORS') or (stuffs=='SCISSORS' and computer=='PAPER') or (stuffs=='PAPER' and computer=='ROCK'):

        print('You win')
    else:
        print('you lose')
print(f'you choose {stuffs} and computer choose {computer}') 
