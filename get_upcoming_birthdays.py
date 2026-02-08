from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        try:
            birthday_date = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        except ValueError:
            continue
        try:
            birthday_this_year = birthday_date.replace(year=today.year)
        except ValueError:
            birthday_this_year = birthday_date.replace(year=today.year, month=3, day=1)

        if birthday_this_year < today:
            birthday_this_year = birthday_date.replace(year=today.year + 1)

        days_delta = (birthday_this_year - today).days

        if 0 <= days_delta <= 7:
            congratulation_date = birthday_this_year

            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)

            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })

    return upcoming_birthdays
