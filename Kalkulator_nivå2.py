

while gjengang == "Ja":
    tall_1 = float(input("Skriv inn det første tallet: "))
    tall_2 = float(input("Skriv inn det andre tallet: "))
    sammensetting = input("Skriv inn hvordan du vil regne (+, -, *, /, **): ")

if sammensetting == "+":
    print(tall_1, "+", tall_2, "=", tall_1 + tall_2)
elif sammensetting == "-":
    print(tall_1, "-", tall_2, "=", tall_1 - tall_2)
elif sammensetting == "*":
    print(tall_1, "*", tall_2, "=", tall_1 * tall_2)
elif sammensetting == "/":
    print(tall_1, "/", tall_2, "=", tall_1 / tall_2)
elif sammensetting == "**":
    print(tall_1, "**", tall_2, "=", tall_1 ** tall_2)
elif sammensetting == "%":
    print(tall_1, "%", tall_2, "=", tall_1 % tall_2)
else:
    print("Ugyldig operasjon.")

