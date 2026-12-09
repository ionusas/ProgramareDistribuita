while True:
    intrare = input("\nIntrodu un număr întreg (sau 'q' pentru ieșire): ").strip()

    if intrare.lower() == "q":
        print("Program încheiat.")
        break

    try:
        numar = int(intrare)
    except ValueError:
        print("Regulă: Introdu doar numere întregi (fără litere sau virgulă/punct).")
        continue

    paritate = "PAR" if numar % 2 == 0 else "IMPAR"

    if numar > 0:
        semn = "pozitiv"
    elif numar < 0:5
        semn = "negativ"
    else:
        semn = "zero (neutru)"

    print(f"Rezultat: {numar} este {paritate} și este un număr {semn}.")