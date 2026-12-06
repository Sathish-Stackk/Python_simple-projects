numbers = [1, 2, 3, 5, 6, 7]
start = min(numbers)
end = max(numbers)

for num in range(start, end + 1):
    if num not in numbers:
        print("Missing number:", num)
