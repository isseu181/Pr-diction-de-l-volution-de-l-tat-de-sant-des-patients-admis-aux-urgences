# app.py
import streamlit as st
from PIL import Image
import eda, deployment, tableau_de_bord

st.set_page_config(page_title="Analyse USAD Drépanocytose", layout="wide")

# ============================
# Barre latérale de navigation
# ============================
st.sidebar.title("Navigation")
page = st.sidebar.radio("Aller à :", [
    "A Propos",
    "Prédiction",
])

# ============================
# A Propos
# ============================
if page == "A Propos":
    # --- Titre réduit et centré ---
    st.markdown(
        "<h2 style='text-align: center; color: black;'>Prédiction de l'évolution de l'état de santé des patients admis aux urgences</h2>",
        unsafe_allow_html=True
    )
    
    st.markdown("""
    Ce projet vise à prédire l’évolution des urgences drépanocytaires grâce à des méthodes d'intelligence artificielle.
    - Mise en place d’un outil interactif permettant aux médecins de visualiser et d’exploiter facilement les résultats
    **Pour utiliser la prédiction :**
    Cliquez sur le menu de navigation à gauche sur **Prédiction** pour accéder à l’outil et entrer les informations du patient.
    """)

    # --- Image centrée et large ---
    image = Image.open("drepano.png")
    col1, col2, col3 = st.columns([1, 3, 1])  # colonne centrale large
    with col2:
        st.image(
            image,
            caption="Urgences drépanocytaires : analyse et prédiction",
            width=800  # largeur augmentée
        )

# ============================
# Déploiement du modèle
# ============================
elif page == "Prédiction":
    deployment.show_deployment()


