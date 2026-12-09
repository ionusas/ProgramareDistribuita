iesire = False

while not iesire:
    print("\n--- GĂSIRE MULTIPLI ---")

    while True:
        intrare_x = input("Introdu numărul x (sau 'q' pentru ieșire): ").strip()
        if intrare_x.lower() == "q":
            iesire = True
            break

        try:
            x = int(intrare_x)
        except ValueError:
            print("Greșit la x: Introdu doar un număr întreg.")
            continue

        if x <= 0:
            print("Greșit la x: Numărul x trebuie să fie mai mare decât 0.")
            continue

        break  # x este valid, trecem mai departe la y

    if iesire:
        break

    while True:
        intrare_y = input(f"Introdu limita maximă y (mai mare decât {x}): ").strip()
        if intrare_y.lower() == "q":
            iesire = True
            break

        try:
            y = int(intrare_y)
        except ValueError:
            print("Greșit la y: Introdu doar un număr întreg.")
            continue

        if y <= x:
            print(f"Greșit la y: Limita trebuie să fie mai mare decât {x}.")
            continue

        break

    if iesire:
        break

    multipli = list(range(x, y, x))
    print(f"Multiplii lui {x} mai mici decât {y}: {multipli}")
    print(f"Total găsiți: {len(multipli)} | Suma lor: {sum(multipli)}")

print("Program încheiat.")