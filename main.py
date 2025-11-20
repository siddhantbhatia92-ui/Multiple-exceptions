try:
    user_age = int(input("PLease enter your age: "))
    parents_age = int(input("Please enter your parents age: "))
    if parents_age/user_age:
        print(parents_age/user_age)
    else:
        raise ZeroDivisionError
except ZeroDivisionError:
    print("Sorry, an exception occured.")
except Exception as err:
    print("Sorry, an exception occured.")
    

