

tall_1 = int(input("Skriv inn det første heltallet: "))
tall_2 = int(input("Skriv inn det andre heltallet: "))                        # Her får brukeren skrive inn tall og hvordan de vil regne ut.
sammensetting = input("Skriv inn hvordan du vil regne (+, -, *, /, **): ")

if sammensetting == "+":
    print(tall_1, "+", tall_2, "=", tall_1 + tall_2)
elif sammensetting == "-":
    print(tall_1, "-", tall_2, "=", tall_1 - tall_2)            # Dette er de forskjellige måtene brukeren kan regne på.
elif sammensetting == "*":
    print(tall_1, "*", tall_2, "=", tall_1 * tall_2)           
elif sammensetting == "/":
    print(tall_1, "/", tall_2, "=", tall_1 / tall_2)            # Koden her printer ut resultatet basert på hvilken regneart brukeren har valgt.
elif sammensetting == "**":
    print(tall_1, "**", tall_2, "=", tall_1 ** tall_2)
else:
    print("Ugyldig operasjon.")                # Hvis brukeren skriver inn en regneart som ikke er med i koden, er det ugyldig.