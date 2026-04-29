import re
import csv

# Données d'entrée
data = {
    "nom": "Jean Paul",
    "telephone": "0341234567",
    "message": "Bonjour, je veux un logo pro pour mon entreprise. Budget 700€"
}

# 1. Nettoyage du téléphone
def nettoyer_telephone(numero):
    if numero.startswith("0"):
        return "+261" + numero[1:]
    return numero

# 2. Analyse du message
def analyser_message(message):
    # Détection du service (simple logique)
    if "logo" in message.lower():
        service = "création logo"
    else:
        service = "inconnu"
    
    # Extraction du budget
    budget_match = re.search(r'(\d+)\s*€', message)
    budget = int(budget_match.group(1)) if budget_match else 0

    return service, budget

# 3. Réponse automatique
def generer_reponse(nom, budget):
    if budget > 500:
        status = "validé"
        message = f"Bonjour {nom}, votre demande est validée.\nVoici votre lien de paiement : https://pay.test/123"
    else:
        status = "refusé"
        message = f"Bonjour {nom}, merci pour votre message.\nVotre budget semble insuffisant pour ce service."
    
    return message, status

# Traitement
telephone = nettoyer_telephone(data["telephone"])
service, budget = analyser_message(data["message"])
reponse, status = generer_reponse(data["nom"], budget)

# 4. Sauvegarde CSV
with open("resultat.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["nom", "telephone", "service", "budget", "status"])
    writer.writerow([data["nom"], telephone, service, budget, status])

# Affichage console
print("Téléphone nettoyé :", telephone)
print("Service détecté :", service)
print("Budget :", budget)
print("\nRéponse :")
print(reponse)