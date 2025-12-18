from datetime import datetime

class CompteBancaire:
    """
    Represents a basic bank account, demonstrating encapsulation principles.
    Attributes:
    - _titulaire (protected): The name of the account holder.
    - __solde (private/name-mangled): The current balance.
    - _operations (protected): A list to track transaction history.
    """
    def __init__(self, titulaire: str, solde_initial: float = 0):
        # Protected attribute (convention)
        self._titulaire = titulaire
        # Private attribute (name mangling)
        self.__solde = solde_initial
        # Protected list for extensions
        self._operations = [] 
        
    def _enregistrer_operation(self, type_op: str, montant: float):
        """Helper method to log operations into the history list."""
        self._operations.append({
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'type': type_op,
            'montant': montant,
            'nouveau_solde': self.__solde
        })

    def deposer(self, montant: float):
        """Adds funds to the account with validation."""
        if montant > 0:
            self.__solde += montant
            self._enregistrer_operation("DEPOT", montant)
        else:
            # For a production system, this would raise a ValueError
            print("Erreur: Le montant déposé doit être positif.")

    def retirer(self, montant: float):
        """Removes funds from the account with validation."""
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            # Log the withdrawal amount as a negative value for clarity in history
            self._enregistrer_operation("RETRAIT", -montant) 
        else:
            print("Erreur: Fonds insuffisants ou montant de retrait invalide.")

    @property
    def solde(self) -> float:
        """
        Property (Getter) to expose the balance in read-only mode.
        Since no @solde.setter is defined, modification is prevented.
        """
        return self.__solde
    
    def afficher_historique(self):
        """Displays the account's transaction history."""
        print(f"\n--- Historique de {self._titulaire} ---")
        if not self._operations:
            print("Aucune opération enregistrée.")
            return
            
        for op in self._operations:
            print(f"[{op['date']}] {op['type']}: {op['montant']:.2f} €. Solde après: {op['nouveau_solde']:.2f} €")


    def __str__(self):
        """String representation of the object for printing."""
        return f"Compte Bancaire | Titulaire: {self._titulaire}, Solde: {self.solde:.2f} €"

# --- Extension: Inheritance ---

class CompteEpargne(CompteBancaire):
    """
    A derived class representing a savings account with an annual interest rate.
    """
    def __init__(self, titulaire: str, taux_interet: float, solde_initial: float = 0):
        # Call the parent's constructor to initialize attributes like __solde
        super().__init__(titulaire, solde_initial) 
        self._taux_interet = taux_interet

    def calculer_interet(self):
        """Calculates and deposits the annual interest."""
        interet_gagne = self.solde * self._taux_interet
        
        # We must use the parent's controlled method (deposer) to modify the balance
        self.deposer(interet_gagne) 
        
        print(f"Intérêts calculés: {interet_gagne:.2f} € ajoutés au compte.")

    def __str__(self):
        """Custom string representation for the savings account."""
        return f"Compte Épargne | Titulaire: {self._titulaire}, Taux: {self._taux_interet*100:.1f}%, Solde: {self.solde:.2f} €"

# --- Usage Example (Demonstration) ---

if __name__ == "__main__":
    
    print("=== Test du CompteBancaire Standard ===")
    compte_standard = CompteBancaire("Ali Benali", 1000)
    print(compte_standard)

    compte_standard.deposer(500)
    compte_standard.retirer(200)
    
    # 1. Access the balance via the read-only property
    print(f"Solde actuel (via property): {compte_standard.solde:.2f} €")

    # 2. Attempt to modify the private attribute directly (Fails the principle, but possible)
    try:
        compte_standard.__solde += 10000 
    except AttributeError:
        # This will fail due to Name Mangling in a naive attempt
        print("Tentative échouée: Accès direct à __solde bloqué par name mangling.") 
    
    # 3. Attempt to set the property (Fails because no setter is defined)
    try:
        compte_standard.solde = 500  
    except AttributeError as e:
        print(f"Tentative échouée: {e} (Propriété en lecture seule).")
        
    compte_standard.afficher_historique()

    # --- Test de la Classe Dérivée ---
    
    print("\n=== Test du CompteEpargne (Héritage) ===")
    compte_epargne = CompteEpargne("Sara Labib", 0.05, 5000) # 5% interest
    print(compte_epargne)
    
    compte_epargne.deposer(1000)
    compte_epargne.calculer_interet()
    print(compte_epargne)
    compte_epargne.afficher_historique()