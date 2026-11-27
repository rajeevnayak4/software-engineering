def greet_user():
    first_name = input('Enter your first name: ')
    last_name = input('Enter your last name: ')

    # print('Hi ' + first_name.capitalize() + ' ' + last_name.capitalize())
    
    space_index = first_name.find(' ')
    first_name = first_name[:space_index]
    last_name = last_name[space_index + 1:]
    
    print('Hi ' + first_name.capitalize() + ' ' + last_name.capitalize())


greet_user()