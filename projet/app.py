from flask import Flask, render_template, request
import re
import csv

app = Flask(__name__)

def nettoyer_telephone(numero):
    if numero.startswith("0"):
        return "+261" + numero[1:]
    return numero

def analyser_message(message):
    if "logo" in message.lower():
        service = "création logo"
    else:
        service = "inconnu"

    match = re.search(r'(\d+)\s*€', message)
    budget = int(match.group(1)) if match else 0

    return service, budget

def generer_reponse(nom, budget):
    if budget > 500:
        status = "validé"
        texte = f"Bonjour {nom}, votre demande est validée.\nVoici votre lien de paiement : https://pay.test/123"
    else:
        status = "refusé"
        texte = f"Bonjour {nom}, merci pour votre message.\nVotre budget semble insuffisant pour ce service."
    
    return texte, status

@app.route("/", methods=["GET", "POST"])
def index():
    resultat = None

    if request.method == "POST":
        nom = request.form["nom"]
        telephone = request.form["telephone"]
        message = request.form["message"]

        tel_nettoye = nettoyer_telephone(telephone)
        service, budget = analyser_message(message)
        reponse, status = generer_reponse(nom, budget)

        # Sauvegarde CSV
        with open("resultat.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["nom", "telephone", "service", "budget", "status"])
            writer.writerow([nom, tel_nettoye, service, budget, status])

        resultat = {
            "telephone": tel_nettoye,
            "service": service,
            "budget": budget,
            "status": status,
            "reponse": reponse
        }

    return render_template("index.html", resultat=resultat)

if __name__ == "__main__":
    app.run(debug=True)