def wfreequency(w):
    words=w.split()
    freequency={}
    for i in words:
        if i in freequency:
            freequency[i]+=1
        else:
            freequency[i]=1
    return freequency  
w=input("enter the string: ")
print(wfreequency(w))              