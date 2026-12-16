import os

from scrapper import getToday
from app.application.use_cases.calculate_hours import calculate_hours
from app.application.use_cases.suggest_exit_time import suggest_exit_time
from app.interfaces.cli.menu import run_menu


def clear_terminal() -> None:
    os.system("cls" if os.name == "nt" else "clear")


if __name__ == "__main__":
    clear_terminal()
    run_menu(
        on_calculate_hours=calculate_hours,
        on_fetch_today_hours=getToday,
        on_suggest_exit_time=suggest_exit_time,
    )
