# Klasse für einen 2D Vektor
class Vektor2D:

    # Konstruktor der Klasse Vektor2D 
    def __init__(self, x_komponente,y_komponente):
        self.x = x_komponente
        self.y = y_komponente

    # Methode der Klasse Vektor2D
    def add(self, other):
        self.x += other.x
        self.y += other.y

    # Methode zum zurücksetzen des Bewegungsvektors auf x=0 und y=0
    def reset(self):
        self.x = 0
        self.y = 0
