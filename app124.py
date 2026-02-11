def treerec(n, num):
    if(n<1 or n>num):
        return
    print(n)
    treerec(n-1, num)
    print(n)
n=int(input("Enter a number: "))
treerec(n, n)