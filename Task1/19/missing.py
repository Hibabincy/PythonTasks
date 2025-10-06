def missing(m):
    n=len(m)+1
    esum=n*(n+1)//2
    asum=0
    for num in m:
        asum+=num
    return esum - asum  
m=list(map(int,input("enter numbers (give space): ").split()))
print(missing(m))       
