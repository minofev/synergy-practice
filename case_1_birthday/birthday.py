from calendar import isleap
from datetime import date


WEEKDAYS = (
    "понедельник",
    "вторник",
    "среда",
    "четверг",
    "пятница",
    "суббота",
    "воскресенье",
)

WEEKDAYS_ACCUSATIVE = (
    "в понедельник",
    "во вторник",
    "в среду",
    "в четверг",
    "в пятницу",
    "в субботу",
    "в воскресенье",
)

DIGITS = {
    "0": (" *** ", "*   *", "*   *", "*   *", " *** "),
    "1": ("  *  ", " **  ", "  *  ", "  *  ", " *** "),
    "2": (" *** ", "*   *", "   * ", "  *  ", "*****"),
    "3": ("**** ", "    *", " *** ", "    *", "**** "),
    "4": ("*  * ", "*  * ", "*****", "   * ", "   * "),
    "5": ("*****", "*    ", "**** ", "    *", "**** "),
    "6": (" *** ", "*    ", "**** ", "*   *", " *** "),
    "7": ("*****", "    *", "   * ", "  *  ", " *   "),
    "8": (" *** ", "*   *", " *** ", "*   *", " *** "),
    "9": (" *** ", "*   *", " ****", "    *", " *** "),
    " ": ("  ", "  ", "  ", "  ", "  "),
}


def weekday_name(birth_date: date) -> str:
    return WEEKDAYS[birth_date.weekday()]


def years_word(age: int) -> str:
    if age % 10 == 1 and age % 100 != 11:
        return "год"
    if 2 <= age % 10 <= 4 and not 12 <= age % 100 <= 14:
        return "года"
    return "лет"


def is_leap_year(year: int) -> bool:
    return isleap(year)


def calculate_age(birth_date: date, today: date | None = None) -> int:
    current_date = today or date.today()
    if birth_date > current_date:
        raise ValueError("Дата рождения не может быть в будущем.")

    birthday_has_passed = (current_date.month, current_date.day) >= (
        birth_date.month,
        birth_date.day,
    )
    return current_date.year - birth_date.year - (not birthday_has_passed)


def render_date(birth_date: date) -> str:
    value = birth_date.strftime("%d %m %Y")
    return "\n".join("  ".join(DIGITS[symbol][row] for symbol in value) for row in range(5))


def read_birth_date() -> date:
    while True:
        try:
            day = int(input("Введите день рождения: "))
            month = int(input("Введите номер месяца рождения: "))
            year = int(input("Введите год рождения: "))
            birth_date = date(year, month, day)
            if birth_date > date.today():
                raise ValueError("Дата рождения не может быть в будущем.")
            return birth_date
        except ValueError as error:
            print(f"Некорректная дата: {error}\nПопробуйте ещё раз.\n")


def main() -> None:
    birth_date = read_birth_date()
    leap_description = "високосным" if is_leap_year(birth_date.year) else "невисокосным"
    age = calculate_age(birth_date)

    print(f"\nВы родились {WEEKDAYS_ACCUSATIVE[birth_date.weekday()]}.")
    print(f"{birth_date.year} год был {leap_description}.")
    print(f"Ваш возраст: {age} {years_word(age)}.")
    print("\nДата рождения на электронном табло:\n")
    print(render_date(birth_date))


if __name__ == "__main__":
    main()
