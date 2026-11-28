# Python formatting string //Practice in class
'''name = 'Isabel'
height = 2.445666
s = 'Name:  {1: .2f}, height: {0}'.format(name, height)
print(s)'''


# Temperature Converter (F to C and C to F) 
temp = input('Enter the temperature starting with C and F: ').capitalize()
if 'C' in temp:
# extract the number from the string
    temp = float(temp.replace('C', '')) 
# formula to calculate c to f is
    print(f'{(temp * 9/5) + 32: .2f}'+'F')
elif 'F' in temp:
# extract the number from the string
    temp = float(temp.replace('F', ''))
# formula to calculate f to c is
    print(f'{(temp - 32) * 5/9: .2f}'+'C')
else:
    print('Invalid input. Please enter the temperature with the unit C or F ')
    
     
