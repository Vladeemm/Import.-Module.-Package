import datetime
from application.salary import calculate_salary
from application.bd.people import get_employees
from dirty_main import *


if __name__ == '__main__':
    months: dict[str, str] = {
        '01': 'января', '02': 'февраля', '03': 'марта', '04': 'апреля',
        '05': 'мая', '06': 'июня', '07': 'июля', '08': 'августа',
        '09': 'сентября', '10': 'октября', '11': 'ноября', '12': 'декабря'
    }

    date = datetime.date.today()
    day = date.strftime("%d")
    month = date.strftime("%m")
    year = date.strftime("%Y")

    mon: str = date.strftime("%m")
    necessary_month: str = months[mon]

    print(f"Сегодняшня дата: {day} {necessary_month} {year} года")
    calculate_salary(100, 30)
    print(f"Сегодняшня дата: {day} {necessary_month} {year} года")
    get_employees()

