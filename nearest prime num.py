##program to find nearest prime number for given number
num=int(input())
temp=num
prime_not_found=True
while prime_not_found==True:
    num+=1
    factors=0
    for i in range(2,num):
        if num%i==0:
            factors+=1
            break
    if factors==0:
        next_prime=num
        break
num=temp

while prime_not_found==True:
    num-=1
    factors=0
    for i in range(2,num):
        if num%i==0:
            factors+=1
            break
    if factors==0:
        # prime_not_found=False
        previous_prime=num
        break

if (temp - previous_prime) < (next_prime - temp):
    print(previous_prime,"is nearest prime number")

elif (temp - previous_prime) == (next_prime - temp):
    print("both are nearest")

else:
    print(next_prime,"is nearest prime number")
