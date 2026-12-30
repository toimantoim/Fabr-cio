peso=float(input('Qual seu peso gordo escroto? '))
altura=float(input('Qual sua altura seu bosta? '))
bmi=peso/(altura**2)
if bmi <18.5:
    print('underweight')
elif bmi <25:
    print('normal weight')
else:
    print('overweight')
