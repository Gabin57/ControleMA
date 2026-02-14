# Controle Maintenance Applicative

## Description

- Auteur : Gabin Humbert 
- Groupe : 3

## Dossiers
- [src](src/) : Contient le code source de l'application
- [Documentation](Documentation/) : Contient les différents documents nécessaires à la bonne compréhension du projet

## Structure

- Language : Python
- Structure : MVC 
    - [Modele](src/modele/) : Contient le fichier de la classe Livre
    - [Controller](src/controller/) : Contient le fichier JSON de base de données des livres
    - [Vue](src/vue/) : Contient le fichier principale de l'application
    - [Tests](src/tests/) : Contient le fichier de tests unitaires

## Exécution

Pour lancer l'application exécuter la commande 
>cd src/vue/ && python3 main.py

Pour lancer les tests exécuter la commande
>cd src/tests/ && python -m unittest 