def fib(n):
    n1=0
    n2=1
    if n==0:
        print(0)
    if n==1:
        print(1)
    else:
        for i in range(n):
            n3=n1+n2
    return fib(n-1)+fib(n-2)
fib(5)
