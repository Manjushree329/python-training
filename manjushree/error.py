num = input("enter the number")
try:
    if not num.isnumeric():
        raise ValueError("input not valid")
except ValueError as e:
    print(e)