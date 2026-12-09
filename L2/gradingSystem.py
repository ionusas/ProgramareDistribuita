while True:
    intrare = input("\nIntrodu scorul (0-100) sau 'q' pentru ieșire: ").strip()

    if intrare.lower() == "q":
        print("Program încheiat.")
        break

    try:
        scor = float(intrare)
    except ValueError:
        print("Regulă: Introdu doar un număr valid.")
        continue

    if scor < 0 or scor > 100:
        print("Regulă: Scorul trebuie să fie între 0 și 100.")
        continue

    if scor >= 90:
        nota = "A"
        status = "Excelent "
    elif scor >= 80:
        nota = "B"
        status = "Foarte bine "
    elif scor >= 70:
        nota = "C"
        status = "Bine "
    elif scor >= 60:
        nota = "D"
        status = "Suficient "
    else:
        nota = "F"
        status = "Insuficient "

    print(f"Scor: {scor}% -> Nota {nota} | {status}")