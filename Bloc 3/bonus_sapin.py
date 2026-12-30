hauteur = int(input("Hauteur : "))

for i in range(hauteur):
    espece = hauteur-i-1
    print(" " * (hauteur - i - 1) + "*" * (2 * i + 1))