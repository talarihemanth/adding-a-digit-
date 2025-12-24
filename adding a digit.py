def adding_a_digit(n):
    out=0
    while n>0:
        rem=n%10
        out=out+rem
        n=n//10
    return out
n=int(input("enter the number :"))
print(adding_a_digit(n))