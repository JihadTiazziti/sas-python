#def double(x):
#    return x * 2

#print(double(4))
#print(double(10) + 1)

#En Python, une fonction sans return renvoie automatiquement None.
"""avec la virgule on fait deux valeurs dans la fonction"""
"""def prix_et_remise(prix):
    return prix, prix * 0.2 

prix, remise = prix_et_remise(100)

print(prix, remise)"""

"""def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2

print("tout va bien")"""
# 1
"""def double_affiche(x):
    print(x * 2)
a = double_affiche(5) #renvoi none parceque je n'ai pas déclaré return  
print("a =",a) """
# 2
"""def double(x):
    return x * 2
assert double(0) == 0
assert double(4) == 9
assert double(-1) == -2
print("tout va bien")"""
# 3

"""def Mention(note):
     if note < 10:
        return "Insuffisant"
     elif note < 12:
        return "Passable"
     elif note < 14:
        return "Assez bien"
     elif note < 16:
        return "Bien"
     else:
        return "Très bien"""
"""Mention1 = Mention(14)
Mention2 = Mention(12)
Mention3 = Mention(18)
print(Mention1) 
print(Mention2)
print(Mention3)    """
"""assert Mention(6) == "Insuffisant"
assert Mention(11) == "Passable"
assert Mention(18) == "Très bien"""
