print("Hallo! Ich bin dein Chatbot. Tippe 'ende', um das Programm zu beenden.")

while True:
    eingabe = input("DU: ")

if eingabe == "hallo":
    print("Chatbot: Hallo! Schön dich zu sehen.")
elif eingabe == "name":
    print("Chatbot: Ich heiße King")
elif eingabe == "hilfe":
    print("Chatbot: Du kannst 'hallo', 'name', 'hilfe' oder 'ende' eingeben.")
elif eingabe == "ende":
    print("Chatbot: Auf Wiedersehen!")

else: print("Chatbot: Das habe ich nicht verstanden.")