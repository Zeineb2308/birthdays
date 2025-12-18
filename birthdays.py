birthdays = {
    'Albert Einstein': '03/14/1879',
    'Benjamin Franklin': '01/17/1706',
    'Ada Lovelace': '12/10/1815',
    'Donald Trump': '06/14/1946',
    'Rowan Atkinson': '01/6/1955'}

def print_birthdays():
    print('Welcome to the birthday dictionary. We know the birthdays of these people:')
    for name in birthdays:
        print(name)

def return_birthday(name):
    if name in birthdays:
        print('{}\'s birthday is {}.'.format(name, birthdays[name]))
    else:
        print('Sadly, we don\'t have {}\'s birthday.'.format(name))


"""
Comment the module goal here.
"""
birthdays = {
    'Albert Einstein': '03/14/1879',
    'Benjamin Franklin': '01/17/1706',
    'Ada Lovelace': '12/10/1815',
    'Donald Trump': '06/14/1946',
    'Rowan Atkinson': '01/6/1955'}

def print_birthdays():
    """Comment the function."""
    print('Welcome to the birthday dictionary. We know the birthdays of these people')
    for name in birthdays:
        print(name)

def return_birthday(name):
    """Comment the function."""
    if name in birthdays:
        print('{}\'s birthday is {}.'.format(name, birthdays[name]))
    else:
        print('Sadly, we don\'t have {}\'s birthday.'.format(name))

def add_birthday_entry(name, birthday):
    """
    Aggiunge una nuova voce al dizionario dei compleanni.
    :param name: Nome della persona (stringa)
    :param birthday: Data di nascita (stringa)
    """
    birthdays[name] = birthday


def get_leap_year_birthdays():
    """
    Ritorna una lista di nomi nati in un anno bisestile usando l'operatore %.
    """
    leap_year_names = []
    for name, date in birthdays.items():
        # Estraiamo l'anno dalla stringa (ultimi 4 caratteri) e lo rendiamo numero
        year = int(date.split('/')[-1])

        # Regola del bisestile:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            leap_year_names.append(name)

    return leap_year_names


import calendar  # Aggiungi questo import in alto


def get_leap_year_birthdays_simple():
    """
    Ritorna una lista di nomi nati in un anno bisestile usando il modulo calendar.
    """
    leap_year_names = []
    for name, date in birthdays.items():
        year = int(date.split('/')[-1])
        # calendar.isleap(year) ritorna True se l'anno è bisestile
        if calendar.isleap(year):
            leap_year_names.append(name)

    return leap_year_names