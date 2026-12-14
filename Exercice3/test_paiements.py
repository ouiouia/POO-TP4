
import unittest

from paiements import CarteBancaire, PayPal, Crypto


class TestPaiements(unittest.TestCase):

    def test_paiement_carte(self):
        carte = CarteBancaire(
            100, "4532015112830366", "123"
        )

        resultat = carte.payer()

        self.assertIn("CarteBancaire", resultat)
        self.assertIn("100.00", resultat)

    def test_paiement_paypal(self):
        paypal = PayPal(
            75, "alice@example.com", "TOKEN_TEST"
        )

        resultat = paypal.payer()

        self.assertIn("PayPal", resultat)
        self.assertIn("75.00", resultat)

    def test_paiement_crypto(self):
        crypto = Crypto(
            200, "WALLET_BTC_001", "BTC"
        )

        resultat = crypto.payer()

        self.assertIn("Crypto", resultat)
        self.assertIn("200.00", resultat)

    def test_montant_invalide(self):
        with self.assertRaises(ValueError):
            PayPal(0, "alice@example.com", "TOKEN_TEST")

    def test_carte_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(
                100, "1234567890123456", "123"
            )

    def test_reseau_invalide(self):
        with self.assertRaises(ValueError):
            Crypto(100, "WALLET001", "DOGE")


if __name__ == "__main__":
    unittest.main()
