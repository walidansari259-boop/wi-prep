notizen = []

def menue():
    print("\n--- Notiz-App ---")
    print("1) Neue Notiz hinzufügen")
    print("2) Alle Notizen anzeigen")
    print("3) Notiz löschen")
    print("4) Beenden")

while True:
    menue()
    wahl = input("Wähle eine Option: ")

    if wahl == "1":
        text = input("Gib deine Notiz ein: ")
        notizen.append(text)
        print("Notiz gespeichert!")

    elif wahl == "2":
        if notizen:
            print("\n--- Deine Notizen ---")
            for i, note in enumerate(notizen, start=1):
                print(f"{i}: {note}")
        else:
            print("Keine Notizen vorhanden.")

    elif wahl == "3":
        if notizen:
            for i, note in enumerate(notizen, start=1):
                print(f"{i}: {note}")
            try:
                nr = int(input("Welche Notiz löschen? Nummer eingeben: "))
                notizen.pop(nr - 1)
                print("Notiz gelöscht!")
            except (ValueError, IndexError):
                print("Ungültige Eingabe!")
        else:
            print("Keine Notizen zum Löschen vorhanden.")

    elif wahl == "4":
        print("Programm beendet.")
        break

    else:
        print("Ungültige Auswahl, bitte nochmal.")
