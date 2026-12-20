Nom = input("Nom: ")
entrades = int(input("Quantes entrades vols? "))
Preu_per_entrada = float(input("Preu per entrada: "))

preu_total = entrades * Preu_per_entrada

if entrades >= 4:
    print("Descompte aplicat!")
    preu_total = preu_total - 5
else:
    print("Sense descompte.")

if preu_total == int(preu_total):
    print("Hola " + Nom + ", el total a pagar és: " + str(int(preu_total)) + " euros")
else:
    print("Hola " + Nom + ", el total a pagar és: " + str(preu_total) + " euros")















