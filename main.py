from models import Produit, Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def afficher_menu():
    print("\n========== GESTION DE LA BOUTIQUE ==========")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Ajouter un client")
    print("4. Lister les clients")
    print("5. Rechercher un client par email")
    print("6. Modifier le prix d'un produit")
    print("0. Quitter")
    print("============================================")


def choisir_base():
    print("\n===== CHOIX DE LA BASE DE DONNEES =====")
    print("1. SQLite")
    print("2. MySQL")

    choix = input("Votre choix : ")

    try:
        if choix == "1":
            dao = SQLiteDAO()

        elif choix == "2":
            dao = MySQLDAO()

        else:
            print("Choix invalide.")
            return None

        return dao

    except Exception as e:
        print("Impossible de se connecter à la base :", e)
        return None


def executer_menu(dao):

    while True:
        afficher_menu()

        choix = input("Votre choix : ")

        try:
            if choix == "1":
                nom = input("Nom du produit : ")
                prix = float(input("Prix du produit : "))

                if prix <= 0:
                    print("Le prix doit être positif.")
                    continue

                produit = Produit(None, nom, prix)
                dao.ajouter_produit(produit)

            elif choix == "2":
                produits = dao.lister_produits()

                print("\n===== LISTE DES PRODUITS =====")

                if not produits:
                    print("Aucun produit trouvé.")

                for produit in produits:
                    print(produit)

            elif choix == "3":
                nom = input("Nom du client : ")
                email = input("Email du client : ")

                client = Client(None, nom, email)
                dao.ajouter_client(client)

            elif choix == "4":
                clients = dao.lister_clients()

                print("\n===== LISTE DES CLIENTS =====")

                if not clients:
                    print("Aucun client trouvé.")

                for client in clients:
                    print(client)

            elif choix == "5":
                email = input("Email à rechercher : ")

                client = dao.rechercher_client(email)

                if client:
                    print("Client trouvé :", client)
                else:
                    print("Aucun client avec cet email.")

            elif choix == "6":
                id_produit = int(input("ID du produit : "))
                nouveau_prix = float(input("Nouveau prix : "))

                if nouveau_prix <= 0:
                    print("Le prix doit être positif.")
                    continue

                dao.modifier_prix(id_produit, nouveau_prix)

            elif choix == "0":
                print("Fermeture du programme.")
                break

            else:
                print("Choix invalide.")

        except ValueError:
            print("Erreur : veuillez saisir une valeur correcte.")

        except Exception as e:
            print("Une erreur est survenue :", e)


if __name__ == "__main__":

    dao = choisir_base()

    if dao is not None:
        try:
            executer_menu(dao)

        finally:
            dao.fermer()
