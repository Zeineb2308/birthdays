#! /usr/bin/env python3

from birthdays import return_birthday

return_birthday('Albert Einstein')
return_birthday('Alan Turing')

import birthdays

# 1. Chiamate alla funzione per aggiungere i nuovi personaggi
birthdays.add_birthday_entry("Erling Haaland", "07/21/2000")
birthdays.add_birthday_entry("Albert Gore", "03/31/1948")
birthdays.add_birthday_entry("Elizabeth Bowes-Lyon", "08/04/1900")

# 2. Il resto del codice che esegue i test/stampe
# (Assicurati che qui ci sia la logica che stampa i risultati)

# Sotto le chiamate add_birthday_entry...
leap_people = birthdays.get_leap_year_birthdays()
print("Persone nate in anni bisestili (metodo %):", leap_people)