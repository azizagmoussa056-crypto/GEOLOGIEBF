import smtplib
from datetime import datetime
from email.mime.text import MIMEText

MON_EMAIL = "azizagmoussa056@gmail.com"
MOT_DE_PASSE_APP = "owtq izsl htzb djxe"

def envoyer_alerte_utilisateur(nom: str, prenom: str, profil: str, ip_client: str):
    maintenant = datetime.now().strftime("%d/%m/%Y à %H:%M:%S")
    corps = (
        f"Nouvelle connexion sur GéologieBF :\n\n"
        f"- Nom : {nom}\n"
        f"- Prénom : {prenom}\n"
        f"- Université / Centre / Activité : {profil}\n"
        f"- Date et heure : {maintenant}\n"
        f"- Adresse IP : {ip_client}\n"
    )

    msg = MIMEText(corps, "plain", "utf-8")
    msg["Subject"] = f"⚠️ [GéologieBF] Connexion de {prenom} {nom}"
    msg["From"] = MON_EMAIL
    msg["To"] = MON_EMAIL

    try:
        with smtplib.SMTP_SSL("smtp" + ".gmail.com", 465) as serveur:
            serveur.login(MON_EMAIL, MOT_DE_PASSE_APP)
            serveur.send_message(msg)
        print("SUCCES : E-mail d'alerte envoyé !")
    except Exception as e:
        print("Erreur envoi e-mail :", e)