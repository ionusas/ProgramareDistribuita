import random

numar_secret = random.randint(1, 20)
incercari = 5

print("Am ales un număr între 1 și 20. Ai 5 încercări să îl ghicești!")

for i in range(incercari):
    ghicire = int(input(f"Încercarea {i + 1}/{incercari}: "))

    if ghicire == numar_secret:
        print("Corect!")
        break
    elif ghicire > numar_secret:
        print("Prea mare")
    else:
        print("Prea mic")
else:
    print(f"Ai rămas fără încercări! Numărul era {numar_secret}.")