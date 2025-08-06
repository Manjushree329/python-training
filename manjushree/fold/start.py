from add import add, sub, mul
from mymodule import checknumber
from mymodule2 import person
result = add(4,5)
print(result)
result=mul(10,3)
print(result)
try:
    checknumber(15)
except Exception as e:
    print(e)

    per=person()
    per.printname("manju")