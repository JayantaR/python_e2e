class exceptionHandle:
    try:
        num = int(input('Enter the number: '))
        print(100/num)
    except ValueError:
        print("Please enter a valid integer")
    except ZeroDivisionError:
        print('Cannot divide by zero')
    else:
        print('Calculations Succeded')
    finally:
        print('Calculation Done')