n=int(input("enter a number"))
reverse=0
temp=n
while temp>0:
    remen=temp%10
    reverse=remen+(reverse*10)
    temp=int(temp/10)
if reverse==n:
    print(n,"is a palindrome number")
else:
    print(n,"is not a palindrome number")