
prix = int(input("Donner un prix : "))
heure = int(input("Donner une heure : "))

if prix < 0 or heure < 0 or heure >= 23:
    print("erreur")

elif heure >= 20 or heure < 6:
    print(f"{prix * 1.5:.2f}")

else:
    print(f"{prix:.2f}")
