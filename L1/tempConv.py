def clasifica_temperatura(celsius):
    if celsius <= 0:
        return "Atenție: Temperatură de îngheț."
    elif celsius <= 15:
        return "Vreme rece."
    elif celsius <= 26:
        return "Temperatură plăcută."
    elif celsius < 100:
        return "Foarte cald / Caniculă."
    else:
        return "Temperatura este foarte ridicată!"


while True:
    print("\n--- CONVERTOR TEMPERATURĂ ---")
    print("1. Celsius -> Fahrenheit")
    print("2. Fahrenheit -> Celsius")
    print("3. Ieșire")

    optiune = input("Alege o opțiune (1/2/3): ").strip()

    if optiune == "3":
        print("Program încheiat.")
        break

    if optiune not in ["1", "2"]:
        print("Regulă: Alege doar 1, 2 sau 3.")
        continue

    try:
        temp = float(input("Introdu temperatura: "))
    except ValueError:
        print("Regulă: Trebuie să introduci un număr valid.")
        continue

    if optiune == "1":
        if temp < -273.15:
            print("Regulă: Temperatura nu poate fi sub zero absolut (-273.15°C).")
            continue
        fahrenheit = temp * 9 / 5 + 32
        print(f"Rezultat: {temp:.1f}°C = {fahrenheit:.1f}°F")
        print("Status:", clasifica_temperatura(temp))

    elif optiune == "2":
        if temp < -459.67:
            print("Regulă: Temperatura nu poate fi sub zero absolut (-459.67°F).")
            continue
        celsius = (temp - 32) * 5 / 9
        print(f"Rezultat: {temp:.1f}°F = {celsius:.1f}°C")
        print("Status:", clasifica_temperatura(celsius))