class Argent:
    def __init__(self):
        self.initialiser_argent()
    def initialiser_argent(self):
        self.somme = 0

    def ajoute_argent(self, ajout):
        self.somme += ajout
        if self.somme < 0:
            initialiser_argent(argent)