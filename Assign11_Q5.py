n = int(input("Enter a number to check wheter it is palindrome: "))
temp = n
rev = 0

while n> 0:
    digit = n % 10
    rev = rev * 10 + digit
    n = n // 10

if temp == rev:
    print("Is palindrome")

else:
    print("Is not palindrome")

   


    