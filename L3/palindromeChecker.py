def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


while True:
    print("\n--- VERIFICATOR PALINDROM ---")
    cuvant = input("Introdu un cuvânt (sau 'q' pentru ieșire): ").strip()

    if cuvant.lower() == "q":
        print("Program încheiat.")
        break

    if not cuvant.isalpha():
        print("Regulă: Introdu un singur cuvânt format doar din litere (fără cifre sau spații).")
        continue

    if len(cuvant) < 2:
        print("Regulă: Cuvântul trebuie să aibă cel puțin 2 litere.")
        continue

    invers = cuvant[::-1]

    if is_palindrome(cuvant):
        print(f"Rezultat: '{cuvant}' ESTE palindrom (citit invers: '{invers}').")
    else:
        print(f"Rezultat: '{cuvant}' NU este palindrom (citit invers: '{invers}').")
