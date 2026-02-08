from datetime import datetime

def get_days_from_today(date):
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d")
        
        current_date = datetime.now()
        
        delta = current_date - target_date

        return delta.days
        
    except ValueError:
        return "Помилка: Неправильний формат дати. Використовуйте формат 'РРРР-ММ-ДД'."
    except TypeError:
        return "Помилка: Вхідні дані мають бути рядком."
