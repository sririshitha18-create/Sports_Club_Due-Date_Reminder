# main.py
# Menu program for the sports club due-date reminder.
# Today is day 0. Overdue bookings have negative days.

from datetime import date
from reminders import bookings  # the list made by reminders.py

today = date.today()

# Step 1: sort the bookings, nearest date first.
# Overdue bookings have the oldest dates, so they come first.
for i in range(len(bookings)):
    for j in range(i + 1, len(bookings)):
        if bookings[i][3] > bookings[j][3]:
            temp = bookings[i]
            bookings[i] = bookings[j]
            bookings[j] = temp

# Step 2: show the menu again and again until the user exits.
while True:
    print()
    print("1. Show all bookings")
    print("2. Show bookings due in N days")
    print("3. Show overdue bookings")
    print("4. Show bookings due tomorrow")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please type a number from 1 to 5.")
        continue

    if choice == 5:
        print("Thank you. Bye!")
        break

    # chosen will hold the bookings we want to show
    chosen = []

    if choice == 1:
        chosen = bookings

    elif choice == 2:
        try:
            n = int(input("Enter number of days: "))
        except ValueError:
            print("Please type a whole number.")
            continue
        if n < 0:
            print("Please type 0 or a bigger number.")
            continue
        for b in bookings:
            if (b[3] - today).days <= n:
                chosen.append(b)

    elif choice == 3:
        for b in bookings:
            if b[3] < today:
                chosen.append(b)

    elif choice == 4:
        for b in bookings:
            if (b[3] - today).days == 1:
                chosen.append(b)

    else:
        print("Please type a number from 1 to 5.")
        continue

    # Step 3: print the chosen bookings with their status
    if len(chosen) == 0:
        print("No bookings found.")

    for b in chosen:
        days = (b[3] - today).days
        if days < 0:
            status = "OVERDUE"
        elif days == 0:
            status = "DUE TODAY"
        elif days == 1:
            status = "DUE TOMORROW"
        else:
            status = "due in " + str(days) + " days"
        print(b[0], "|", b[1], "|", b[2], "|", b[3], "|", b[4], "|", status)