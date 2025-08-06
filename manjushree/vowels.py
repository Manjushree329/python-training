def vowel(string):
    vowels=[a,e,i,o,u,A,E,I,O,U]
    v=[]
    c=0
    for char in string:
        if char in vowels:
            c+=1
            v.append(char)
    print(c)
    print(v)
inp=input("type a sting....")
vowel(inp)
