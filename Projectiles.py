import random

def chosir_dechet(dico):
    tab = ["verte","jaune","noire"]
    a = random.randint(2)
    choisi = dico[tab[a]]
    b = random.randint(len(choisi))
    return choisi[b]

