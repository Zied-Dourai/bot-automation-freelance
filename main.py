import csv
from dataclasses import dataclass
from pathlib import Path

from sendgrid_client import send_email



# === 1. Modèle de données ===

@dataclass
class Prospect:
    prenom: str
    nom: str
    email: str
    entreprise: str
    secteur: str


# === 2. Lecture du fichier CSV ===

def load_prospects(csv_path: str) -> list[Prospect]:
    path = Path(csv_path)

    if not path.exists():
        raise FileNotFoundError(f"Le fichier {csv_path} est introuvable.")

    prospects: list[Prospect] = []

    with path.open(mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        expected_fields = {"prenom", "nom", "email", "entreprise", "secteur"}
        missing = expected_fields - set(reader.fieldnames or [])
        if missing:
            raise ValueError(
                f"Le fichier CSV doit contenir les colonnes : {', '.join(expected_fields)}. "
                f"Colonnes manquantes : {', '.join(missing)}"
            )

        for row in reader:
            prospect = Prospect(
                prenom=row["prenom"].strip(),
                nom=row["nom"].strip(),
                email=row["email"].strip(),
                entreprise=row["entreprise"].strip(),
                secteur=row["secteur"].strip(),
            )
            prospects.append(prospect)

    return prospects


# === 3. Génération du message personnalisé ===

BASE_TEMPLATE = """Bonjour {prenom},

Je suis freelance spécialisé en automatisation et scripts Python pour le secteur {secteur}.
J’aide des entreprises comme {entreprise} à gagner du temps sur leurs processus répétitifs
(par exemple : reporting, intégrations entre outils, génération de documents, etc.).

Seriez-vous ouvert à un échange de 15 minutes pour voir ce que l’on pourrait automatiser chez {entreprise} ?

Bien à vous,
[Ton prénom / nom]
Freelance AI-Augmented Developer
"""


def generate_message(prospect: Prospect, template: str = BASE_TEMPLATE) -> str:
    return template.format(
        prenom=prospect.prenom,
        nom=prospect.nom,
        email=prospect.email,
        entreprise=prospect.entreprise,
        secteur=prospect.secteur,
    )


# === 4. Paramètre pratique pour tester ===
SEND_EMAILS = True  


# === 5. Fonction principale ===

def main():
    csv_file = "prospects.csv"
    print(f"🔎 Chargement des prospects depuis {csv_file}...\n")

    try:
        prospects = load_prospects(csv_file)
    except Exception as e:
        print(f"❌ Erreur lors du chargement du fichier : {e}")
        return

    if not prospects:
        print("⚠️ Aucun prospect trouvé dans le fichier CSV.")
        return

    print(f"✅ {len(prospects)} prospect(s) chargé(s).\n")

    for i, prospect in enumerate(prospects, start=1):
        print("=" * 80)
        print(f"Prospect #{i} - {prospect.prenom} {prospect.nom} <{prospect.email}>")
        print("-" * 80)

        message = generate_message(prospect)
        print(message)  # 👈 on garde l’affichage console, utile pour debug

        subject = f"Automatisation pour {prospect.entreprise}"

        if SEND_EMAILS:
            try:
                # Pour l'email HTML, on convertit les sauts de ligne en <br>
                body_html = message.replace("\n", "<br>")
                send_email(prospect.email, subject, body_html)
                print(f"📤 Email envoyé à {prospect.email}")
            except Exception as e:
                print(f"❌ Erreur lors de l'envoi à {prospect.email} : {e}")
        else:
            print("✉️ [MODE TEST] Email NON envoyé (SEND_EMAILS = False)")

        print("=" * 80)
        print()


if __name__ == "__main__":
    main()
