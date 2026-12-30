print('Welcome to python pizza deliveries')
price=0

size=input('What size do you pizza? S ,M or L : ')
pepp=input('Do you want pepperoni on your pizza? Y or N: ')
extra_cheese=input('Do you want extra cheese ? Y or N : ')
if size=='S':
   price=15.0
   if pepp=='Y':
        price=price+2
   if extra_cheese=='Y':
           price=price+1
   print(f'You ordered a {size} pizza and the bill is ${price}')        
elif size=='M':
    price=20.0
    if pepp=='Y':
        price=price+3
    if extra_cheese=='Y':
            price=price+1
    print(f'You ordered a {size} pizza and the bill is ${price}') 
else:
     price=25.0
     if pepp=='Y':
           price=price+3
     if extra_cheese=='Y':
           price=price+1
     print(f'You ordered a {size} pizza and the bill is ${price}')
   
