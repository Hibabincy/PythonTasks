def largest():
    a=int(input("enter the first number: ")) 
    b=int(input("enter the second number: "))
    c=int(input("enter the third number: "))
    if a>=b and a>=c:
        return f"{a} is largest"
    elif b>=a and b>=c:
        return f"{b} is largest"
    else:
        return f"{c} is largest"
print(largest())                