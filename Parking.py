FREE_MINUTES = 15
FIRST_HOUR = 20000
NEXT_HOUR = 15000
DAILY_CAP = 150000

car_count = 0
free_count = 0
total_income = 0

fee_max = -1
max_plate = ""

print("=" * 40)
print(" Parking Fee Calculator")
print("=" * 40)

while True:
    print()

    plate = input("Plate: ").strip()

    if plate.lower() == "end":
        break

    if plate == "":
        print("Plate cannot be empty.")
        continue

    while True:
        text = input("Parked Minutes: ").strip()

        if text.isdecimal() and int(text) > 0:
            minutes = int(text)
            break

        print("Please enter a positive whole number.")

    if minutes <= FREE_MINUTES:
        fee = 0
    else:
        hours = (minutes + 59) // 60

        if hours == 1:
            fee = FIRST_HOUR
        else:
            fee = FIRST_HOUR + (hours - 1) * NEXT_HOUR

    if fee > DAILY_CAP:
        fee = DAILY_CAP

    car_count += 1
    total_income += fee

    if fee == 0:
        free_count += 1

    if fee > fee_max:
        fee_max = fee
        max_plate = plate

    print(f"{plate}: {minutes} minutes = {fee:,} Toman")

print()
print("=" * 40)
print(" FINAL REPORT")
print("=" * 40)

if car_count == 0:
    print("No cars were recorded.")

else:
    average_fee = total_income / car_count

    print(f"Cars: {car_count}")
    print(f"Free cars: {free_count}")
    print(f"Total income: {total_income:,} Toman")
    print(f"Highest fee: {fee_max:,} Toman")
    print(f"Plate: {max_plate}")
    print(f"Average fee: {average_fee:,.2f} Toman")

print("=" * 40)