try:
    zahl = int(input("GIb eine Zahl ein:"))
    ergebnis = 10 / zahl
    print("Ergebnis:", ergebnis)

except ValueError:
    print("Bitte gib eine gültige Zahl ein!")

except ZeroDivisionError:
    print("Teilen durch 0 ist nicht erlaubt!")