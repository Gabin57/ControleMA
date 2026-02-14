import json


class Livre:
    def __init__(self, titre: str, auteur: str, annee_publication: int):
        self.titre = titre
        self.auteur = auteur
        self.annee_publication = annee_publication

    def rechercher_livre(self, nom_livre: str):
        with open("../controller/livres.json", "r", encoding="utf-8") as fichier:
            livres = json.load(fichier)
        for i in livres.values():
            if i["titre"] == nom_livre:
                return i
        return "Livre non trouvé"

    def ajouter_livre(self, titre: str, auteur: str, annee_publication: int):
        with open("../controller/livres.json", "r", encoding="utf-8") as fichier:
            livres = json.load(fichier)

        livres[titre] = {
            "titre": titre,
            "auteur": auteur,
            "annee_publication": annee_publication,
        }

        with open("../controller/livres.json", "w", encoding="utf-8") as fichier:
            json.dump(livres, fichier, indent=4, ensure_ascii=False)

    def lister_livres(self):
        with open("../controller/livres.json", "r", encoding="utf-8") as fichier:
            livres = json.load(fichier)
        return list(livres.values())

    def __str__(self):
        return f"{self.titre} par {self.auteur} ({self.annee_publication})"
