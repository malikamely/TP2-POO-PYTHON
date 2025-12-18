import uuid
from datetime import datetime

# --- CLASSE COMPOSÉE (Le "Whole") ---
class CompteBancaire:
    """
    Représente un compte bancaire encapsulé, incluant un ID unique et un historique.
    """
    def __init__(self, solde_initial: float = 0.0):
        # Extension 1: Identifiant unique et privé
        self.__id_compte = str(uuid.uuid4())
        self.__solde = solde_initial
        self._operations = [] # Extension 3: Historique
        
    def _enregistrer_operation(self, type_op: str, montant: float):
        """Enregistre une opération validée dans l'historique."""
        self._operations.append({
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'type': type_op,
            'montant': montant,
            'nouveau_solde': self.__solde
        })

    def deposer(self, montant: float):
        """Ajoute des fonds avec validation et enregistrement."""
        if montant > 0:
            self.__solde += montant
            self._enregistrer_operation("DEPOT", montant)
        else:
            print("Erreur (CompteBancaire): Le montant déposé doit être positif.")

    def retirer(self, montant: float):
        """Retire des fonds avec validation et enregistrement."""
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._enregistrer_operation("RETRAIT", -montant)
        else:
            print("Erreur (CompteBancaire): Fonds insuffisants ou montant invalide.")

    @property
    def solde(self) -> float:
        """Propriété en lecture seule pour le solde (remplace get_solde())."""
        return self.__solde
    
    @property
    def id_compte(self) -> str:
        """Propriété pour l'accès en lecture seule à l'ID."""
        return self.__id_compte
        
    def generer_releve(self):
        """Extension 3: Génère un relevé d'opérations."""
        print(f"\n--- Relevé du Compte ID: {self.id_compte[:8]}... (Solde: {self.solde:.2f} €) ---")
        if not self._operations:
            print("Aucune opération enregistrée.")
            return
            
        for op in self._operations:
            print(f"[{op['date']}] {op['type']}: {op['montant']:.2f} €. Solde après: {op['nouveau_solde']:.2f} €")
            

# --- CLASSE CONTENEUR (Le "Part") ---
class Client:
    """
    Représente un client, qui possède une liste de CompteBancaire (Composition).
    """
    def __init__(self, nom: str):
        self.nom = nom
        # Extension 2: Lier plusieurs comptes à un même client via une liste
        self.comptes = [] 

    def ajouter_compte(self, solde_initial: float = 0.0):
        """Crée et associe une nouvelle instance de CompteBancaire au client."""
        nouveau_compte = CompteBancaire(solde_initial)
        self.comptes.append(nouveau_compte)
        print(f"Nouveau compte créé pour {self.nom} (ID: {nouveau_compte.id_compte[:8]}...).")
        # Renvoie l'objet compte pour manipulation externe si nécessaire
        return nouveau_compte 

    def afficher(self):
        """Affiche le nom du client et le solde de tous ses comptes."""
        print(f"\n--- Fiche Client : {self.nom} ---")
        if not self.comptes:
            print("  Aucun compte associé.")
            return

        solde_total = 0.0
        for i, compte in enumerate(self.comptes):
            print(f"  Compte n°{i+1} (ID: {compte.id_compte[:8]}...): {compte.solde:.2f} €")
            solde_total += compte.solde
            
        print(f"  SOLDE GLOBAL : {solde_total:.2f} €")


# --- EXEMPLE D'UTILISATION (Extensions incluses) ---

if __name__ == "__main__":
    
    # Création du client et de ses comptes
    client_yassir = Client("Yassir")
    
    # Compte standard (Compte n°1)
    compte_principal = client_yassir.ajouter_compte(solde_initial=500)
    
    # Compte secondaire (Compte n°2)
    compte_reserve = client_yassir.ajouter_compte(solde_initial=2000)

    # Opérations sur le compte principal
    compte_principal.deposer(300)
    compte_principal.retirer(50)
    
    # Opération sur le compte de réserve
    compte_reserve.retirer(500)
    
    # Affichage de la situation globale
    client_yassir.afficher()
    # Résultat attendu du compte principal: 500 + 300 - 50 = 750.0€
    # Résultat attendu du compte de réserve: 2000 - 500 = 1500.0€

    # Génération du relevé pour le compte principal
    compte_principal.generer_releve()