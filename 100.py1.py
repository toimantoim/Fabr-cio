#Welcome to the tip calculator!
bill=eval(input('What was the total bill? '))
tip=eval(input('How much tip would you like to give? 10,12, or 15? '))
split=eval(input('How many people to split the bill? '))
bill_total=bill+(bill*tip/100)
each_person=bill_total/split
print(f'Each person should pay: ${round(each_person, 2)}')
