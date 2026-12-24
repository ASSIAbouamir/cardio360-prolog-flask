# 🩺 Cardio360 - Système Expert d'Évaluation Cardiovasculaire

[English version](README.md)

![Chatbot sur la maladie coronarienne](docs/screenshot.png)

> **Ce n'est pas un outil médical.** Les règles ne citent aucune source clinique et n'ont pas été validées.

**Cardio360** est un projet étudiant de système expert en cardiologie. Il combine la puissance de raisonnement logique de **SWI-Prolog** pour l'évaluation des risques cliniques et le framework **Flask** pour offrir une interface utilisateur web moderne, réactive et intuitive.

L'application permet aux patients d'évaluer leurs facteurs de risque pour différentes pathologies cardiovasculaires à l'aide de chatbots conversationnels, de planifier des rendez-vous avec des confirmations par email, et de générer des rapports de diagnostic détaillés au format PDF.

---

## 🚀 Fonctionnalités Clés

1. **💬 Chatbots Experts Cardiovasculaires** :
   - **Coronarienne** (`/coronie`) : Évaluation de la maladie coronarienne (`cad_chatbot.pl`).
   - **Insuffisance Cardiaque** (`/heart_failure_chatbot`) : Diagnostic et prévention de l'insuffisance cardiaque (`heart_failure_chatbot.pl`).
   - **Maladies Thrombo-Emboliques (MTE)** (`/mte_chatbot`) : Évaluation du risque thromboembolique (`thrombo_embolic_chatbot.pl`).
   - **Accident Vasculaire Cérébral (AVC)** (`/stroke_chatbot`) : Évaluation des risques d'AVC (`avc_chatbot.pl`).
   - **Valves Cardiaques** (`/Heart_Valve_Disease`) : Diagnostic lié aux maladies valvulaires (`hvd_chatbot_Valve.pl`).
   - **Diagnostic Général** (`/diagnostic`) : Chatbot global d'évaluation (`chatbot_diagnostic.pl`).

2. **🧠 Moteur de Décision Prolog (Base de Connaissances)** :
   - Utilisation de règles logiques et de faits médicaux pour calculer le score de risque basé sur les symptômes déclarés et les antécédents.
   - Pondération dynamique des symptômes (ex: tabagisme, essoufflement, antécédents d'infarctus) pour calculer des scores de sévérité.

3. **📅 Prise de Rendez-vous & SMTP** :
   - Module de planification de consultations avec les médecins.
   - Envoi automatique d'e-mails de confirmation de rendez-vous contenant les détails (médecin, date, heure) via un serveur SMTP (Gmail).

4. **📄 Rapports PDF** :
   - Rapport téléchargeable après le formulaire de risque.

5. **🎨 Interface Utilisateur Premium** :
   - Design professionnel responsive ("Klinik") basé sur Bootstrap, enrichi par des animations CSS interactives.

---

## 📂 Structure du Projet

```filepath
projet_prolog/
│
├── app.py                      # Point d'entrée principal Flask & Configuration SMTP
├── pdf_utils.py                # Ancien générateur de reçus (non utilisé)
├── prolog_utils.py             # Aides communes aux chatbots
├── generate_pdf.py             # Script auxiliaire de test PDF
│
# --- Blueprints Python (Routage et logique des chatbots) ---
├── coronie.py                  # Logique du chatbot Maladie Coronarienne
├── heart_failure_chatbot.py    # Logique du chatbot Insuffisance Cardiaque
├── mte_chatbot.py              # Logique du chatbot Maladies Thrombo-Emboliques
├── stroke_chatbot.py           # Logique du chatbot AVC (Stroke)
├── Heart_Valve_Disease.py      # Logique du chatbot Maladies Valvulaires
├── diagnostic.py               # Logique du chatbot Diagnostic Général
│
# --- Bases de Connaissances Prolog (.pl) ---
├── cad_chatbot.pl              # Règles et faits pour la maladie coronarienne
├── heart_failure_chatbot.pl    # Règles pour l'insuffisance cardiaque
├── thrombo_embolic_chatbot.pl  # Règles pour le thromboembolisme (MTE)
├── avc_chatbot.pl              # Règles pour l'AVC
├── hvd_chatbot_Valve.pl        # Règles pour les valves cardiaques
├── chatbot_diagnostic.pl       # Règles pour le diagnostic général
├── Arythmie.pl                 # Base de connaissances Arythmie
├── Prevention_Tips.pl          # Base de connaissances Conseils Prévention
├── Risk Assessment.pl          # Évaluation globale des risques
└── Symptoms_Evaluation.pl      # Évaluation clinique des symptômes
│
# --- Interfaces Frontend & Ressources ---
├── templates/                  # Pages HTML (Home, Services, Contact, Chatbots)
├── static/                     # CSS, SASS/SCSS, JS, Images et bibliothèques
```

---

## ⚙️ Prérequis

### 1. SWI-Prolog
Puisque le projet utilise `pyswip` pour exécuter du code Prolog, **SWI-Prolog** doit être installé sur la machine hôte.
* **Windows** : Télécharger et installer depuis [swi-prolog.org](https://www.swi-prolog.org/Download.html) ou utiliser winget :
  ```powershell
  winget install --id SWI-Prolog.SWI-Prolog --source winget
  ```

> [!IMPORTANT]
> Pour que Python (`pyswip`) trouve la DLL de SWI-Prolog sur Windows, assurez-vous d'ajouter le répertoire `bin` de SWI-Prolog (ex: `C:\Program Files\swipl\bin`) à la variable d'environnement `PATH` du système.

### 2. Dépendances Python
Installez les bibliothèques requises :
```bash
pip install -r requirements.txt
```

---

## 🚀 Lancement de l'Application

1. Assurez-vous que le service SWI-Prolog est correctement installé et accessible.
2. Démarrez l'application Flask :
   ```bash
   cd projet_prolog
   python app.py
   ```
3. Ouvrez votre navigateur et accédez à :
   ```
   http://127.0.0.1:5000/
   ```

---

## 🩺 Exemple d'Évaluation (Logique Prolog)

Le calcul du risque cardiaque s'appuie sur la pondération définie dans les fichiers `.pl` (ex: `chatbot_diagnostic.pl`) :
- **Tabagisme (Smoking)** : Facteur de poids `6`
- **Hypertension** : Facteur de poids `7`
- **Essoufflement (Shortness of breath)** : Facteur de poids `11`
- **Antécédent de crise cardiaque** : Facteur de poids `10`

Si le score accumulé dépasse le seuil défini, le système recommande automatiquement une consultation d'urgence ou fournit des conseils de prévention personnalisés.

---

## Tests

```bash
pip install pytest
pytest
```

## Limites

- Une seule personne à la fois peut utiliser un chatbot : la conversation est commune à tout le serveur.
- Le questionnaire MTE reprend les questions de l'AVC.
- Plusieurs fichiers `.pl`, comme `Arythmie.pl`, sont des brouillons que l'application ne charge pas.
