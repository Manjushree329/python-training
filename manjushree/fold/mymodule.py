def checknumber(num):
    if (num<100):
        raise ValueError("number should be greater than 100")
    else:
        print("number is ok")