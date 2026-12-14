
from abc import ABC, abstractmethod

class Paiement(ABC):

    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit etre positif.")

        self._montant = montant

    @abstractmethod
    def payer(self):
        pass

class CarteBancaire(Paiement):

    def __init__(self, montant, numero, cvv):
        super().__init__(montant)

        numero = numero.replace(" ", "")

        if not self.verifier_luhn(numero):
            raise ValueError("Numero de carte invalide.")

        if not cvv.isdigit() or len(cvv) not in (3, 4):
            raise ValueError("CVV invalide.")

        self._numero = numero
        self._cvv = cvv

    @staticmethod
    def verifier_luhn(numero):
        if not numero.isdigit() or not 12 <= len(numero) <= 19:
            return False

        chiffres = [int(c) for c in numero]

        for i in range(len(chiffres) - 2, -1, -2):
            chiffres[i] *= 2

            if chiffres[i] > 9:
                chiffres[i] -= 9

        return sum(chiffres) % 10 == 0

    def payer(self):
        return (
            f"Paiement CarteBancaire de {self._montant:.2f} € "
            f"effectue avec la carte ****{self._numero[-4:]}."
        )

class PayPal(Paiement):

    def __init__(self, montant, email, token):
        super().__init__(montant)

        if "@" not in email or "." not in email:
            raise ValueError("Adresse email invalide.")

        if not token:
            raise ValueError("Token invalide.")

        self._email = email
        self._token = token

    def payer(self):
        return (
            f"Paiement PayPal de {self._montant:.2f} € "
            f"effectue pour {self._email}."
        )
class Crypto(Paiement):

    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)

        reseau = reseau.upper()

        if not wallet_id:
            raise ValueError("Identifiant du portefeuille invalide.")

        if reseau not in ("BTC", "ETH"):
            raise ValueError("Reseau non pris en charge.")

        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return (
            f"Paiement Crypto de {self._montant:.2f} € "
            f"effectue sur le reseau {self._reseau}."
        )


# Fonction de traitement polymorphique
def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


if __name__ == "__main__":

    paiements = [
        CarteBancaire(100, "4532015112830366", "123"),
        CarteBancaire(250, "6011111111111117", "456"),

        PayPal(75, "alice@example.com", "TOKEN_TEST_001"),
        PayPal(150, "bob@example.com", "TOKEN_TEST_002"),

        Crypto(200, "WALLET_BTC_001", "BTC"),
        Crypto(300, "WALLET_ETH_001", "ETH")
    ]

    traiter_paiements(paiements)
