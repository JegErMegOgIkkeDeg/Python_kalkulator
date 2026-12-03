

tall_1 = int(input("Skriv inn det første heltallet: "))
tall_2 = int(input("Skriv inn det andre heltallet: "))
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
else:
    print("Ugyldig operasjon.")
