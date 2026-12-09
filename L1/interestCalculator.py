while True:
    print("\n--- CALCULATOR DOBÂNDĂ SIMPLĂ ---")
    intrare = input("Introdu suma principală (sau 'q' pentru ieșire): ").strip()

    if intrare.lower() == "q":
        print("Program încheiat.")
        break

    try:
        principal = float(intrare)
        rate = float(input("Introdu rata anuală a dobânzii (ex. 5, 6, 10): "))
        time = float(input("Introdu perioada în ani: "))
    except ValueError:
        print("Regulă: Introdu doar valori numerice valide.")
        continue

    if principal <= 0 or rate <= 0 or time <= 0:
        print("Regulă: Suma, rata și timpul trebuie să fie numere mai mari decât 0.")
        continue

    interest = (principal * rate * time) / 100
    total = principal + interest

    if time <= 1:
        tip_perioada = "termen scurt"
    elif time <= 5:
        tip_perioada = "termen mediu"
    else:
        tip_perioada = "termen lung"

    print(f"\nRezultate ({tip_perioada}):")
    print(f"- Dobânda acumulată: {interest:.2f}")
    print(f"- Suma totală la final: {total:.2f}")