import mysql.connector
from mysql.connector import Error
from models import Produit, Client


class MySQLDAO:

    def __init__(self):
        try:
            # Connexion au serveur MySQL
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password=""
            )

            curseur = self.conn.cursor()

            # Création de la base de données
            curseur.execute("CREATE DATABASE IF NOT EXISTS boutique")

            curseur.close()
            self.conn.close()

            # Connexion à la base boutique
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="boutique"
            )

            self.creer_tables()
            print("Connexion MySQL réussie.")

        except Error as e:
            print("Erreur de connexion MySQL :", e)
            raise

    def creer_tables(self):
        curseur = self.conn.cursor()

        curseur.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                prix DOUBLE NOT NULL
            )
        """)

        curseur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(100) NOT NULL,
                email VARCHAR(150) NOT NULL UNIQUE
            )
        """)

        self.conn.commit()
        curseur.close()

    # Ajouter un produit
    def ajouter_produit(self, produit):
        try:
            curseur = self.conn.cursor()

            curseur.execute(
                "INSERT INTO produits (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix)
            )

            self.conn.commit()
            print("Produit ajouté avec succès.")
            curseur.close()

        except Error as e:
            self.conn.rollback()
            print("Erreur lors de l'ajout du produit :", e)

    # Lister tous les produits
    def lister_produits(self):
        curseur = self.conn.cursor()

        curseur.execute("SELECT * FROM produits")
        lignes = curseur.fetchall()

        produits = []

        for ligne in lignes:
            produit = Produit(ligne[0], ligne[1], ligne[2])
            produits.append(produit)

        curseur.close()
        return produits

    # Ajouter un client
    def ajouter_client(self, client):
        try:
            curseur = self.conn.cursor()

            curseur.execute(
                "INSERT INTO clients (nom, email) VALUES (%s, %s)",
                (client.nom, client.email)
            )

            self.conn.commit()
            print("Client ajouté avec succès.")
            curseur.close()

        except Error as e:
            self.conn.rollback()
            print("Erreur lors de l'ajout du client :", e)

    # Lister tous les clients
    def lister_clients(self):
        curseur = self.conn.cursor()

        curseur.execute("SELECT * FROM clients")
        lignes = curseur.fetchall()

        clients = []

        for ligne in lignes:
            client = Client(ligne[0], ligne[1], ligne[2])
            clients.append(client)

        curseur.close()
        return clients

    # Rechercher un client par email
    def rechercher_client(self, email):
        curseur = self.conn.cursor()

        curseur.execute(
            "SELECT * FROM clients WHERE email = %s",
            (email,)
        )

        ligne = curseur.fetchone()
        curseur.close()

        if ligne:
            return Client(ligne[0], ligne[1], ligne[2])

        return None

    # Modifier le prix d'un produit
    def modifier_prix(self, id_produit, nouveau_prix):
        try:
            curseur = self.conn.cursor()

            curseur.execute(
                "UPDATE produits SET prix = %s WHERE id = %s",
                (nouveau_prix, id_produit)
            )

            self.conn.commit()

            if curseur.rowcount > 0:
                print("Prix modifié avec succès.")
            else:
                print("Produit introuvable.")

            curseur.close()

        except Error as e:
            self.conn.rollback()
            print("Erreur lors de la modification :", e)

    # Fermer la connexion
    def fermer(self):
        if self.conn and self.conn.is_connected():
            self.conn.close()
            print("Connexion MySQL fermée.")