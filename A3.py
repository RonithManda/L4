n1=float(input("enter the first number"))
n2=float(input("enter the second number"))
while n2!=0:
    t=n2
    n2=n1%n2
    n1=t
hcf=n1
print("the greatest common factor is",hcf)