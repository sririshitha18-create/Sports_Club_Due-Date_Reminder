# reminders.py
# Reads sports.txt ONE time and keeps the bookings in a list called bookings.
# Each booking is a small list: [id, member, facility, due_date, type]

from datetime import datetime

bookings = []

try:
    data_file = open("sports.txt", "r")
    for line in data_file:
        line = line.strip()
        if line == "":
            continue  # skip empty lines

        parts = line.split("|")  # cut the line at every |

        try:
            # strip() removes the extra spaces around each part
            booking_id = parts[0].strip()
            member = parts[1].strip()
            facility = parts[2].strip()
            due_date = datetime.strptime(parts[3].strip(), "%Y-%m-%d").date()
            booking_type = parts[4].strip()
            bookings.append([booking_id, member, facility, due_date, booking_type])
        except (IndexError, ValueError):
            # IndexError = line has too few parts, ValueError = bad date
            print("Skipped a bad line:", line)

    data_file.close()

except FileNotFoundError:
    print("sports.txt not found. Keep it in the same folder as main.py.")