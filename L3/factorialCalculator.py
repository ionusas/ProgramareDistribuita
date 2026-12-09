def factorial(n):
    rezultat = 1
    for i in range(1, n + 1):
        rezultat *= i
    return rezultat


print("--- CALCULATOR FACTORIAL (n!) ---")

while True:
    intrare = input("\nIntrodu un număr întreg pozitiv (sau 'q' pentru ieșire): ").strip()

    if intrare.lower() == "q":
        print("Program încheiat.")
        break

    try:
        numar = int(intrare)
    except ValueError:
        print("Greșit: Introdu doar un număr întreg (fără litere sau virgulă). Mai încearcă o dată.")
        continue

    if numar < 0:
        print("Greșit: Factorialul nu există pentru numere negative. Introdu 0 sau un număr pozitiv.")
        continue

    rezultat = factorial(numar)

    if 1 <= numar <= 10:
        termeni = " x ".join(str(i) for i in range(1, numar + 1))
        print(f"Rezultat: {numar}! = {termeni} = {rezultat}")
    else:
        print(f"Rezultat: {numar}! = {rezultat}")
