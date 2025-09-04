import random
import math

zufall = random.randint(1,10)
print("Zufallszahl:", zufall)

zahl = 16
wurzel = math.sqrt(zahl)
print(f"Die Wurzel von {zahl} ist {wurzel}")

basis = 2
exponent = 5
potenz = math.pow(basis, exponent)
print(f"{basis} hoch {exponent} = {potenz}")

wert = 5.12345
print("Gerundet auf 2 Nachkommastellen:", round(wert, 2))
