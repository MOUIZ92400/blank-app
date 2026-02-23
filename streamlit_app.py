import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# --- CONFIGURATION GOOGLE SHEETS ---
# Remplacez par vos propres accès si nécessaire
INFO = {
  "type": "service_account",
  "project_id": "votre-projet-id",
  "private_key_id": "votre-cle-id",
  "private_key": "-----BEGIN PRIVATE KEY-----\n...VOTRE_CLE_ICI...\n-----END PRIVATE KEY-----\n",
  "client_email": "votre-email-service-account@gserviceaccount.com",
  "client_id": "votre-id",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/votre-email"
}

# Connexion sécurisée
SCOPE = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
creds = Credentials.from_service_account_info(INFO, scopes=SCOPE)
client = gspread.authorize(creds)

# Nom de votre fichier Google Sheets (assurez-vous de l'avoir partagé avec l'email du service account)
SHEET_NAME = "ERP_SASU_Data" 

# --- INTERFACE STREAMLIT ---
st.set_page_config(page_title="ERP SASU Mobile", page_icon="📊")

st.title("📊 ERP SASU Mobile")
st.subheader("Enregistrement des Stocks")

# Formulaire de saisie
with st.form("form_inventaire"):
    date_saisie = st.date_input("Date", datetime.now())
    produit = st.text_input("Nom du produit")
    quantite = st.number_input("Quantité", min_value=1, step=1)
    prix_achat = st.number_input("Prix d'achat unitaire (€)", min_value=0.0, step=0.01)
    
    submit = st.form_submit_button("🚀 Enregistrer dans Google Sheets")

if submit:
    try:
        # Ouvrir la feuille
        sheet = client.open(SHEET_NAME).sheet1
        
        # Préparer la ligne
        nouvelle_ligne = [str(date_saisie), produit, quantite, prix_achat, quantite * prix_achat]
        
        # Ajouter la ligne
        sheet.append_row(nouvelle_ligne)
        
        st.success(f"✅ Produit '{produit}' enregistré avec succès !")
    except Exception as e:
        st.error(f"Erreur de connexion : {e}")
        st.info("Vérifiez que vous avez bien créé un fichier Google Sheets nommé 'ERP_SASU_Data' et que vous l'avez partagé avec l'adresse email de votre service account.")

# --- AFFICHAGE DU STOCK ---
if st.button("👁️ Voir l'état des stocks"):
    try:
        sheet = client.open(SHEET_NAME).sheet1
        data = sheet.get_all_records()
        df = pd.DataFrame(data)
        st.dataframe(df)
    except:
        st.warning("Aucune donnée trouvée ou fichier inaccessible.")
