Nom = input("nom: ")
entrades = int(input("Quantes entrades vols? "))




Preu_per_entrada = 8

print("preu per entrada:", Preu_per_entrada)
preu_total = entrades * Preu_per_entrada
if entrades >= 4:
    print("Descompte aplicat !")
    preu_total = preu_total - 5
print(f"Hola {Nom}, el total a pagar és: {preu_total} euros")















