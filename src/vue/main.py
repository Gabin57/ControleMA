import Livre
Livre.path.append('../modele')

print("Menu:")
print("1. Rechercher un livre")
print("2. Ajouter un livre")
print("3. Lister les livres")
print("4. Quitter")

choix = input("Entrez votre choix: ")

# Si le choix est 1, on demande à l'utilisateur d'entrer le titre du livre à rechercher, puis on appelle la méthode rechercher_livre de la classe Livre pour afficher les informations du livre trouvé ou un message indiquant que le livre n'a pas été trouvé.
if choix == "1":
    nom_livre = input("Entrez le titre du livre à rechercher: ")
    while not nom_livre.strip():
        print("Le titre du livre ne peut pas être vide. Veuillez réessayer.")
        nom_livre = input("Entrez le titre du livre à rechercher: ")
    resultat = Livre.rechercher_livre(nom_livre)
    print (resultat)

# Si le choix est 2, on demande à l'utilisateur d'entrer les informations du livre à ajouter, puis on appelle la méthode ajouter_livre de la classe Livre pour ajouter le livre à la liste.
elif choix == "2":
    nom_livre = input("Entrez le titre du livre à ajouter: ")
    auteur = input("Entrez l'auteur du livre: ")
    annee_publication = input("Entrez l'année de publication du livre: ")
    while not nom_livre.strip() or not auteur.strip() or not annee_publication.strip():
        print("Le titre du livre ne peut pas être vide. Veuillez réessayer.")
        nom_livre = input("Entrez le titre du livre à ajouter: ")
        auteur = input("Entrez l'auteur du livre: ")
        annee_publication = input("Entrez l'année de publication du livre: ")
    Livre.ajouter_livre(nom_livre, auteur, int(annee_publication))
    print("Livre ajouté avec succès.")

# Si le choix est 3, on appelle la méthode lister_livres pour afficher tous les livres disponibles. Si le choix est 4, on affiche un message d'au revoir et on termine le programme.
elif choix == "3":
    livres = Livre.lister_livres()
    for livre in livres:
        print(livre)
        
# Si le choix est 4, on affiche un message d'au revoir et on termine le programme.
elif choix == "4":
    print("Au revoir!")
    
# Si le choix ne correspond à aucune des options valides, on affiche un message d'erreur et on invite l'utilisateur à réessayer.
else:
    print("Choix invalide. Veuillez réessayer.")