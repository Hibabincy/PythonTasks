def swap_numbers(a,b):
    a,b=b,a
    return a,b    
a=int(input("enter first number:"))
b=int(input("enter second number:"))
print(swap_numbers(a,b))
