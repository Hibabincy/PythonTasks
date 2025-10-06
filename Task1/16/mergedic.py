def merge(d,m):
    dic={}
    for i in d:
        dic[i]=d[i]
    for i in m:
        dic[i]=m[i]
    return dic
d={"a":12,"b":11} 
m={"c":10,"d":9}
print(merge(d,m))           