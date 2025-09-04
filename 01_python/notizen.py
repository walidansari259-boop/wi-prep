with open("meine_notizen.txt", "w", encoding="utf-8") as f:
    f.write("Das ist meine erste Notiz. \n")
    f.write("Heute lerne ich Python!\n")

print("Notizen wurden gespeichert.")

with open("meine_notizen.txt", "r", encoding="utf-8") as f:
    inhalt = f.read()

print("\nInhalt der Datei:")
print(inhalt)