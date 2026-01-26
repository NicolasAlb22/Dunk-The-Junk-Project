class Argent:
    def __init__(self):
        self.initialiser_argent(self)

    def ajoute_argent(self, ajout):
        self.argent += ajout
        if self.argent < 0:
            self.initialiser_argent()

    def initialiser_argent(self):
        self.argent = 0

