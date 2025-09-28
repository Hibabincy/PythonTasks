def allprime(n):
    p=[]
    for num in range(2,n+1):
        is_prime= True
        for i in range(2,int(num**0.5)+1):
            if num % i==0:
                is_prime=False
                break
        if is_prime:
            p.append(num)
    return p
n=100
print(allprime(n))            
