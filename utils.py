

# VIRKŅU FUNKCIJAS

def capitalize(text):
    """
    Padara pirmo burtu lielo.

    Parametri:
        text (str): Ievades virkne.

    Atgriež:
        str: Virkne ar lielo pirmo burtu.

    Piemērs:
        >>> capitalize("hello")
        'Hello'
    """
    if not isinstance(text, str):
        raise TypeError("text jābūt str tipa vērtībai")

    if text == "":
        return ""

    return text[0].upper() + text[1:]


def truncate(text, max_len=20):
    """
    Apgriež virkni līdz norādītajam garumam un pievieno "..." ja nepieciešams.

    Parametri:
        text (str): Ievades virkne.
        max_len (int): Maksimālais garums (noklusējums: 20).

    Atgriež:
        str: Apgrieztā virkne.

    Piemērs:
        >>> truncate("Šis ir ļoti garš teksts", 10)
        'Šis ir ļo...'
    """
    if not isinstance(text, str):
        raise TypeError("text jābūt str tipa vērtībai")
    if not isinstance(max_len, int) or max_len < 0:
        raise ValueError("max_len jābūt nenegatīvam veselam skaitlim")

    if len(text) <= max_len:
        return text

    return text[:max_len] + "..."


def count_words(text):
    """
    Saskaita vārdus virknē.

    Parametri:
        text (str): Ievades virkne.

    Atgriež:
        int: Vārdu skaits.

    Piemērs:
        >>> count_words("Sveika pasaule!")
        2
    """
    if not isinstance(text, str):
        raise TypeError("text jābūt str tipa vērtībai")

    words = text.split()
    return len(words)


# SKAITĻU FUNKCIJAS

def clamp(num, low, high):
    """
    Ierobežo skaitli dotajā diapazonā [low, high].

    Parametri:
        num (int | float): Skaitlis.
        low (int | float): Apakšējā robeža.
        high (int | float): Augšējā robeža.

    Atgriež:
        int | float: Skaitlis diapazonā.

    Piemērs:
        >>> clamp(15, 0, 10)
        10
    """
    if not all(isinstance(x, (int, float)) for x in (num, low, high)):
        raise TypeError("Visiem parametriem jābūt skaitļiem")
    if low > high:
        raise ValueError("low nedrīkst būt lielāks par high")

    if num < low:
        return low
    if num > high:
        return high
    return num


def is_prime(num):
    """
    Pārbauda, vai skaitlis ir pirmskaitlis.

    Parametri:
        num (int): Skaitlis.

    Atgriež:
        bool: True, ja pirmskaitlis; citādi False.

    Piemērs:
        >>> is_prime(7)
        True
    """
    if not isinstance(num, int):
        raise TypeError("num jābūt veselam skaitlim")
    if num < 2:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


def factorial(n):
    """
    Aprēķina n! (faktoriālu).

    Parametri:
        n (int): Nenegatīvs vesels skaitlis.

    Atgriež:
        int: n faktoriāls.

    Izņēmumi:
        ValueError: Ja n < 0.

    Piemērs:
        >>> factorial(5)
        120
    """
    if not isinstance(n, int):
        raise TypeError("n jābūt veselam skaitlim")
    if n < 0:
        raise ValueError("n jābūt >= 0")

    result = 1
    for i in range(2, n + 1):
        result *= i

    return result


# SARAKSTU FUNKCIJAS

def total(numbers):
    """
    Aprēķina saraksta elementu summu (bez sum()).

    Parametri:
        numbers (list): Skaitļu saraksts.

    Atgriež:
        int | float: Elementu summa.

    Piemērs:
        >>> total([1, 2, 3])
        6
    """
    if not isinstance(numbers, list):
        raise TypeError("numbers jābūt sarakstam")

    result = 0
    for num in numbers:
        if not isinstance(num, (int, float)):
            raise TypeError("Visiem elementiem jābūt skaitļiem")
        result += num

    return result


def average(numbers):
    """
    Aprēķina saraksta elementu vidējo aritmētisko.

    Parametri:
        numbers (list): Skaitļu saraksts.

    Atgriež:
        float: Vidējā vērtība.

    Izņēmumi:
        ValueError: Ja saraksts ir tukšs.

    Piemērs:
        >>> average([2, 4, 6])
        4.0
    """
    if not isinstance(numbers, list):
        raise TypeError("numbers jābūt sarakstam")
    if len(numbers) == 0:
        raise ValueError("Saraksts nedrīkst būt tukšs")

    return total(numbers) / len(numbers)


# DEMONSTRĀCIJA

if __name__ == "__main__":
    print("Virkņu funkcijas:")
    print(capitalize("hello"))
    print(truncate("Šis ir ļoti garš teksts piemēram demonstrācijai", 25))
    print(count_words("Sveika mana skaistā pasaule"))

    print("\nSkaitļu funkcijas:")
    print(clamp(15, 0, 10))
    print(is_prime(29))
    print(factorial(5))

    print("\nSarakstu funkcijas:")
    print(total([1, 2, 3, 4]))
    print(average([10, 20, 30]))