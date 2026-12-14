
class Animal:
    def parler(self):
        raise NotImplementedError(
            "Cette méthode doit être redéfinie"
        )
class Chien(Animal):
    def parler(self):
        return "Ouaf !"
def faire_parler(animal):
    print(animal.parler())
class Chat(Animal):
    def parler(self):
        return "Miaou !"
def faire_parler(animal):
    print(animal.parler())
class Vache(Animal):
    def parler(self):
        return "Meuh !"
class Robot:
    def parler(self):
        return "Bonjour, je suis un robot !"

if __name__ == "__main__":
    animaux = [
        Chien(),
        Chat(),
        Chien(),
        Vache(),
        Robot()
    ]

    for a in animaux:
        faire_parler(a)
        