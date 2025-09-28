def find_common(a,b):
    common=[]
    for i in a:
        if i in b and i not in common:
            common.append(i)
    return common
numa=[1,5,7,9,0,55,3,25,49]
numb=[4,2,5,7,9,8,4,23,49]
print(find_common(numa,numb))         
