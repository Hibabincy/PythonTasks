def anagrame(a,b):
    if len(a)!= len(b):
        return False
    a=a.lower()
    b=b.lower()
    count={}
    for i in a:
        if i in count:
            count[i]+=1
        else:
            count[i]=1   
    for i in b:
        if i in count:
            count[i]-=1
        else:
            return False
    for k in count:
        if count[k]!=0:
            return False
    return True
a=input("first string: ")
b=input("second string: ")
if anagrame(a,b):
    print("strings are anagrame")
else:
    print("strings are not anagrame")    
      

