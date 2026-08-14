def add_odd_numbers(n):
    sum = 0

    for i in range(1, n + 1):
        if i % 2 != 0:
            sum = sum + i

    return sum


n = int(input("Enter a number: "))

result = add_odd_numbers(n)

print("Sum of odd numbers =", result)