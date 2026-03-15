# import calendar

# calendar.setfirstweekday(calendar.SUNDAY)
# print(calendar.weekheader(3))

from datetime import date
today = date.today()

print("Today's date:", today)

# from datetime import datetime
# current_time = datetime.now().strftime("%Y-%m-%d %H:%M")

"""
| Code | Meaning          | Example |
| ---- | ---------------- | ------- |
| `%Y` | Year (4 digits)  | 2025    |
| `%m` | Month (2 digits) | 10      |
| `%d` | Day (2 digits)   | 31      |
| `%H` | Hour (24-hour)   | 19      |
| `%I` | Hour (12-hour)   | 07      |
| `%M` | Minute           | 45      |
| `%S` | Second           | 23      |
| `%p` | AM / PM          | PM      |
| `%A` | Day name         | Friday  |
| `%B` | Month name       | October |
"""