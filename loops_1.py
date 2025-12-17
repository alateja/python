##Write a python program to find prime number or not
num=int(input())
factors=0
for i in range(1,num+1):
    if num%i==0:
        factors+=1
        
if factors==2:
    print(num,"is a prime number")
else:
    print(num,"is not a prime number")

##Write a python program to find sum of even and sum of odd digits
num=int(input())
even_sum=0
odd_sum=0
while num!=0:
    digit=num%10
    if digit%2==0:
        even_sum+=digit
    else:
        odd_sum+=digit
    num=num//10
print("even sum is:",even_sum)
print("odd sum is:",odd_sum)

