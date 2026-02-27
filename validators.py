

def is_email(text):
    """
    Pārbauda vai teksts ir vienkāršs e-pasts.
    Nosacījumi: satur '@' un punktu domēna daļā.

    :param text: str
    :return: bool
    """
    if not isinstance(text, str):
        return False

    if "@" not in text:
        return False

    name, _, domain = text.partition("@")

    return bool(name and "." in domain and not domain.startswith("."))


def is_phone_number(text):
    """
    Pārbauda vai telefona numurs atbilst Latvijas formātam:
    +371 XXXXXXXX (8 cipari).

    :param text: str
    :return: bool
    """
    if not isinstance(text, str):
        return False

    if not text.startswith("+371 "):
        return False

    number = text[5:]
    return len(number) == 8 and number.isdigit()


def is_valid_age(age):
    """
    Pārbauda vai vecums ir vesels skaitlis diapazonā 0–150.

    :param age: int
    :return: bool
    """
    return isinstance(age, int) and 0 <= age <= 150


def is_strong_password(text):
    """
    Pārbauda vai parole:
    - ir vismaz 8 simboli gara
    - satur vismaz vienu burtu
    - satur vismaz vienu ciparu

    :param text: str
    :return: bool
    """
    if not isinstance(text, str) or len(text) < 8:
        return False

    has_letter = any(c.isalpha() for c in text)
    has_digit = any(c.isdigit() for c in text)

    return has_letter and has_digit


def is_valid_date(text):
    """
    Pārbauda vai datums ir formātā YYYY-MM-DD.
    Pamata pārbaude bez kalendāra precizitātes.

    :param text: str
    :return: bool
    """
    if not isinstance(text, str):
        return False

    parts = text.split("-")
    if len(parts) != 3:
        return False

    year, month, day = parts

    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return False

    if not (len(year) == 4 and len(month) == 2 and len(day) == 2):
        return False

    return True



# TESTI (palaižot python validators.py)

if __name__ == "__main__":

    print("EMAIL TESTI:")
    print(is_email("anna@inbox.lv"))   # True
    print(is_email("anna"))            # False
    print(is_email("anna@"))           # False

    print("\nPHONE TESTI:")
    print(is_phone_number("+371 26123456"))  # True
    print(is_phone_number("26123456"))       # False
    print(is_phone_number("+371 1234"))      # False

    print("\nAGE TESTI:")
    print(is_valid_age(0))      # True (robeža)
    print(is_valid_age(150))    # True (robeža)
    print(is_valid_age(151))    # False

    print("\nPASSWORD TESTI:")
    print(is_strong_password("Pass1234"))  # True
    print(is_strong_password("password"))  # False
    print(is_strong_password("12345678"))  # False

    print("\nDATE TESTI:")
    print(is_valid_date("2024-05-10"))  # True
    print(is_valid_date("24-05-10"))    # False
    print(is_valid_date("2024/05/10"))  # False