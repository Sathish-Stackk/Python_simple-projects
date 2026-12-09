daily_usage = []

for day in range(1, 8):
    usage = float(input(f"Enter data used on day {day} (GB): "))
    daily_usage.append(usage)

total = sum(daily_usage)
average = total / 7

print("Weekly usage:", round(total, 2), "GB")
print("Daily average:", round(average, 2), "GB")
