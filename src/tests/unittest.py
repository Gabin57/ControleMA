import unittest
import Livre
Livre.path.append('../modele')

class TestLivre(unittest.TestCase):

    def test_rechercher_livre(self):
        self.assertEqual(Livre.rechercher_livre("Le Petit Prince"), "Livre non trouvé")
        self.assertEqual(Livre.rechercher_livre("Le Petit Prince", "auteur"), "Antoine de Saint-Exupéry")

if __name__ == "__main__":
    unittest.main()