n = int(input("Enter a number to Count: "))

count = 0

while n> 0:
    count+= 1
    n = n // 10

print(count)