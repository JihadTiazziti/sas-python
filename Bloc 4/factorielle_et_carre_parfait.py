def factorielle(n):
    resultat=1
    for i in range(1,n+1):
     resultat*=i
    return resultat 
print(factorielle(5))
#Methode 1 de carre
"""def est_carre_parfait(nombre): 
   if nombre<0:
    return False
   racine = int(nombre**0.5)
   return racine * racine == nombre
print(est_carre_parfait(49))
print(est_carre_parfait(0))"""
#Methode 2 de carre
def est_carre_parfait(nombre):
    if nombre < 0:
        return False
    for i in range(0,nombre + 1):
        if i * i == nombre:
            return True
    return False
print(est_carre_parfait(0))
