#Take input from the user 
num = int(input(" Enter a number "))
sum = 0
temp = num #find the sum of the cube of each digit 
while temp > 0 :
    digit = temp % 10
    sum += digit**3
    temp //= 10
#display the result
if num == sum :
    print(num,"It is an armstrong number ")
else :
    print(num,"It is not an armstrong number ")        