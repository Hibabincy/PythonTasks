def poly(x):
    a3=3
    a2=2
    a1=1
    a0=5
    print(f"\nf(x)={a3}x**3 + {a2}x**2 + {a1}x + {a0}")
    return a3*x**3 + a2*x**2 + a1*x + a0,a3,a2,a1,a0

x=int(input("Enter x: "))
val,a3,a2,a1,a0=poly(x)
print(f"\nf({x})={a3}({x})**3 + {a2}({x})**2 + {a1}({x}) + {a0}")
print("\nValue of f(x)=",val,"\n")
