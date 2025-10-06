def sum_digit(d):
    result=0
    for i in str(d):
        result+=int(i)
    return result    
d=int(input("enter a number: "))    
print(sum_digit(d))
