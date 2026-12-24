n = int(input("Enter a number u want to reverse: "))
reverse = 0

while n> 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print(reverse)    