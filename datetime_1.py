from datetime import date

exam = date(2026, 6, 1)
print(exam)
print(exam.year, exam.month, exam.day)

from datetime import date
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
d = date (2026, 11, 12)
print(d.weekday())
print(DAYS[d.weekday()])

from datetime import date

today = date(2026, 11, 12)
new_year = date(2027, 1, 1)
left = new_year - today
print(left)
print(left.days, "days until New Year")

from datetime import date, timedelta

bought = date(2026, 11, 12)
print("Warranty valid until:", bought + timedelta(days=365))
print("In 2 weeks:", bought + timedelta(weeks=2))
print("Yesterday:", bought - timedelta(days=1))

from datetime import date 

d = date(2026, 8, 24)
print(d.strftime("%d.%m.%Y"))
print(d.strftime("%d/%m/%y"))
print(f"Independence Day: {d:%d.%m.%Y}")

from datetime import datetime

start = datetime(2026, 11, 12, 18, 30)
end = datetime(2026, 11, 12, 20, 45)
film = end - start
print("Start:", start.strftime("%d.%m.%Y %H:%M"))
print("Duration:", film)
print("Minutes:", int(film.total_seconds() // 60))

from datetime import datetime, timedelta
 
text = input("Date (DD.MM.YYYY):")
d = datetime.strptime(text, "%d.%m.%Y").date()
print("Date:", d)
print("Month:", d.month)
print("In a week:", d + timedelta(days=7))

from datetime import date

d = date(2026, 9, 1)
print(d.strftime("%d.%m.%Y"))

from datetime import date

birthday = date(2010, 12, 20)
today = date(2026, 11, 12)
age = today.year - birthday.year
if (today.month, today.day) <(birthday.month, birthday.day):
    age -= 1
print("Age:", age)

from datetime import date, timedelta

bought = date(2026, 11, 12)
best_before = bought + timedelta(days=7)
print("Valid through:", best_before.strftime("%d.%m.%Y"))

from datetime import date

DAYS = ["Monday", "Thuesday", "Wednesday", "Thursday", "Friday", "Saturday","Sunday"]
d = date(1991, 8, 24)
print(DAYS[d.weekday()])

from datetime import date, datetime

today = date(2026, 11, 12)
text = input("Event day:")
event = datetime.strptime(text, "%d.%m.%Y").date()
print("Days remaining:", (event - today).days)

from datetime import datetime, timedelta

start = datetime(2026, 11, 12, 19, 40)
end = start + timedelta(hours=2, minutes=25)
print("End 0", end.strftime("%H:%M"))












