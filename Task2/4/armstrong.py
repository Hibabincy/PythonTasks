def armstrnrec(start,end):
    if start>end:
        return
    s=str(start)
    total=0
    for ch in s:
        total+=int(ch)**len(s)
    if total==start:
        print(start)
    armstrnrec(start+1,end)

s=int(input("Enter start of range:"))
e=int(input("Enter end of range:"))
print("Armstrong numbers in range:")
armstrnrec(s,e)
