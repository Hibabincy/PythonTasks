def second_largest(n):
    n=list(set(n))
    n.sort()
    if len(n) <= 1:
        return "there is no second largest number occures"
    else:
        return n[-2]

n=[11,123,6,9,2,0,1,4,6,123,134,56,7,35,24,677,35,13,5]

print(second_largest(n))   
