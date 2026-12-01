# Python formatting string //Practice in class
'''name = 'Isabel'
height = 2.445666
s = 'Name:  {1: .2f}, height: {0}'.format(name, height)
print(s)'''

'''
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

# option 2
def convert_temperature():
# Prompt until a valid C or F temperature is entered and print the conversion.
    while True:
        temp_input = input('Enter the temperature starting with C and F: ').strip().upper()

        has_c = 'C' in temp_input
        has_f = 'F' in temp_input
        if has_c == has_f:
            print('Invalid input. Please enter the temperature with the unit C or F ')
            continue

        unit = 'C' if has_c else 'F'
        try:
            temp = float(temp_input.replace(unit, '', 1).strip())
        except ValueError:
            print('Invalid input. Please enter the temperature with the unit C or F ')
            continue

        if unit == 'C':
            print(f'{(temp * 9 / 5) + 32:.2f}F')
        else:
            print(f'{(temp - 32) * 5 / 9:.2f}C')
        break


if __name__ == '__main__':
    convert_temperature()
'''



'''strings = ['Hello', 'World', 'Python']
print(''.join(strings))
print(','.join(strings))
print('\n'.join(strings))
print('-'.join(strings))


L=[1,2,2,3]
L2 = [4,5]
L.append(L2)
print(L)
L.extend(L2)
print(L)
L.append(3,6,7)
print(L)'''

bird_counts = {'kea': 42, 'waka': 14, 'kiwi': 56}
print(bird_counts.get('kea'))
print(bird_counts.items())