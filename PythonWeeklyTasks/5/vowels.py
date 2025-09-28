def vowelsConsonants(n):
    dic={"a","e","i","o","u"}
    v=0
    c=0
    for i in n:
        if i in dic:
            v += 1
        else:
            c += 1
    return f"count of vowels: {v} \ncount of consonents: {c}"
n=input("enter the string: ")       
print(vowelsConsonants(n))    