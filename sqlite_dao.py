import sqlite3
from models import Produit, Client


class SQLiteDAO:

    def __init__(self):
        try:
            self.conn = sqlite3.connect("boutique.db")
            self.creer_tables()
            print("Connexion SQLite réussie.")

        except sqlite3.Error as e:
            print("Erreur SQLite :", e)
            raise

    def creer_tables(self):
        curseur = self.conn.cursor()

        curseur.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)

        curseur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
        """)

        self.conn.commit()

    # Ajouter un produit
    def ajouter_produit(self, produit):
        try:
            curseur = self.conn.cursor()

            curseur.execute(
                "INSERT INTO produits (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )

            self.conn.commit()
            print("Produit ajouté avec succès.")

        except sqlite3.Error as e:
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

        return produits

    # Ajouter un client
    def ajouter_client(self, client):
        try:
            curseur = self.conn.cursor()

            curseur.execute(
                "INSERT INTO clients (nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )

            self.conn.commit()
            print("Client ajouté avec succès.")

        except sqlite3.Error as e:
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

        return clients

    # Rechercher un client par email
    def rechercher_client(self, email):
        curseur = self.conn.cursor()

        curseur.execute(
            "SELECT * FROM clients WHERE email = ?",
            (email,)
        )

        ligne = curseur.fetchone()

        if ligne:
            return Client(ligne[0], ligne[1], ligne[2])

        return None

    # Modifier le prix d'un produit
    def modifier_prix(self, id_produit, nouveau_prix):
        try:
            curseur = self.conn.cursor()

            curseur.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (nouveau_prix, id_produit)
            )

            self.conn.commit()

            if curseur.rowcount > 0:
                print("Prix modifié avec succès.")
            else:
                print("Produit introuvable.")

        except sqlite3.Error as e:
            self.conn.rollback()
            print("Erreur lors de la modification :", e)

    # Fermer la connexion
    def fermer(self):
        if self.conn:
            self.conn.close()
            print("Connexion SQLite fermée.")
