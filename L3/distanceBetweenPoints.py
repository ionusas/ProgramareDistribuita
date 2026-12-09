import math


def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def citeste_coordonata(nume):
    while True:
        valoare = input(f"Introdu coordonata {nume} (sau 'q' pentru ieșire): ").strip()
        if valoare.lower() == "q":
            return None
        try:
            return float(valoare)
        except ValueError:
            print(f"Greșit la {nume}: Introdu un număr valid (ex. 3 sau -4.5). Mai încearcă o dată.")


print("--- CALCULATOR DISTANȚĂ EUCLIDIANĂ ---")

while True:
    print("\nPunctul A (x1, y1):")
    x1 = citeste_coordonata("x1")
    if x1 is None:
        break

    y1 = citeste_coordonata("y1")
    if y1 is None:
        break

    print("\nPunctul B (x2, y2):")
    x2 = citeste_coordonata("x2")
    if x2 is None:
        break

    y2 = citeste_coordonata("y2")
    if y2 is None:
        break

    dist = distance(x1, y1, x2, y2)

    if dist == 0:
        print(f"\nRezultat: Punctele ({x1}, {y1}) și ({x2}, {y2}) sunt identice (distanța este 0).")
    else:
        print(f"\nRezultat: Distanța dintre ({x1}, {y1}) și ({x2}, {y2}) este {dist:.2f}")

print("Program încheiat.")
