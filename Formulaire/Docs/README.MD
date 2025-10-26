# 🎉 Système de Recrutement Club FARHA - EMSI Casablanca

Application web complète pour gérer les candidatures au Club FARHA de l'EMSI Casablanca.

## 📋 Fonctionnalités

### Frontend
- ✅ Formulaire de candidature élégant et responsive
- ✅ Validation des champs en temps réel
- ✅ Messages de succès/erreur
- ✅ Design aux couleurs du club (noir, or, vert EMSI)

### Backend
- ✅ API REST avec Flask
- ✅ Base de données SQLite
- ✅ Endpoints pour CRUD complet
- ✅ Export CSV des données
- ✅ Statistiques en temps réel

### Dashboard Admin
- ✅ Visualisation de toutes les candidatures
- ✅ Statistiques dynamiques
- ✅ Filtres et recherche
- ✅ Vue détaillée de chaque candidature
- ✅ Export CSV

## 🚀 Installation Rapide

### 1. Prérequis
```bash
Python 3.7+
pip
```

### 2. Installation
```bash
# Cloner ou télécharger le projet
cd projet-farha

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Installer les dépendances
pip install Flask==2.3.0 Flask-CORS==4.0.0
```

### 3. Démarrage

**Terminal 1 - Backend:**
```bash
python app.py
```
Le serveur démarre sur http://localhost:5000

**Terminal 2 - Frontend:**
```bash
# Option 1: Ouvrir directement les fichiers HTML dans le navigateur
# Option 2: Utiliser un serveur local
python -m http.server 8000
```

Puis ouvrir:
- Formulaire: http://localhost:8000/index.html
- Dashboard Admin: http://localhost:8000/admin.html

## 📁 Structure du Projet

```
projet-farha/
│
├── app.py                  # Backend Flask (API)
├── index.html              # Formulaire de candidature
├── admin.html              # Dashboard administrateur
├── farha_members.db        # Base de données (auto-créée)
└── README.md              # Ce fichier
```

## 🔌 API Endpoints

### POST `/submit`
Soumettre une candidature
```json
{
  "prenom": "Ahmed",
  "nom": "Alaoui",
  "email": "ahmed@emsi.ma",
  "telephone": "0612345678",
  "campus": "Maarif",
  "niveau": "2ème année",
  "sorties": "Oui",
  "sociable": "4",
  "raison": "Je veux contribuer..."
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "Candidature soumise avec succès! 🎉",
  "member_id": 1
}
```

### GET `/membres`
Récupérer tous les membres
```json
{
  "membres": [...],
  "total": 25
}
```

### GET `/membre/<id>`
Récupérer un membre spécifique

### GET `/stats`
Obtenir les statistiques
```json
{
  "total_membres": 25,
  "par_campus": [
    {"campus": "Maarif", "count": 10},
    ...
  ],
  "par_niveau": [
    {"niveau": "2ème année", "count": 8},
    ...
  ]
}
```

### GET `/export`
Télécharger toutes les données en CSV

## 🎨 Personnalisation

### Changer l'URL de l'API

**Dans index.html (ligne ~191):**
```javascript
const API_URL = 'http://votre-serveur.com';
```

**Dans admin.html (ligne ~247):**
```javascript
const API_URL = 'http://votre-serveur.com';
```

### Ajouter des Campus

**Dans app.py, index.html et admin.html**, ajoutez les options dans les listes déroulantes.

### Modifier les Couleurs

Les couleurs principales sont:
- Noir: `#000000`
- Or: `#D4AF37`
- Vert EMSI: `#4CAF50`
- Gris: `#333333`, `#f5f5f5`

## 🔒 Sécurité

### Pour la Production

1. **Variables d'environnement:**
```python
import os
SECRET_KEY = os.environ.get('SECRET_KEY')
DATABASE = os.environ.get('DATABASE_URL', 'farha_members.db')
```

2. **Validation renforcée:**
```python
from email_validator import validate_email
```

3. **Rate Limiting:**
```python
from flask_limiter import Limiter
limiter = Limiter(app, default_limits=["200 per day", "50 per hour"])
```

4. **HTTPS obligatoire:**
```python
if not request.is_secure:
    return redirect(request.url.replace("http://", "https://"))
```

5. **Authentification Admin:**
```python
from flask_httpauth import HTTPBasicAuth
auth = HTTPBasicAuth()

@app.route('/admin')
@auth.login_required
def admin():
    ...
```

## 🌐 Déploiement

### Option 1: Heroku (Gratuit)

```bash
# Créer les fichiers nécessaires
echo "web: gunicorn app:app" > Procfile
echo "python-3.10.0" > runtime.txt

# Installer Gunicorn
pip install gunicorn
pip freeze > requirements.txt

# Déployer
heroku create farha-club
git init
git add .
git commit -m "Initial commit"
git push heroku main
```

### Option 2: PythonAnywhere (Gratuit)

1. Créer un compte sur pythonanywhere.com
2. Upload des fichiers
3. Configurer Web App
4. Activer

### Option 3: Render (Gratuit)

1. Connecter votre repo GitHub
2. Sélectionner "Web Service"
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`

## 📊 Base de Données

### Structure de la table `membres`

| Colonne | Type | Description |
|---------|------|-------------|
| id | INTEGER | Clé primaire auto-incrémentée |
| prenom | TEXT | Prénom du candidat |
| nom | TEXT | Nom du candidat |
| email | TEXT | Email (unique) |
| telephone | TEXT | Numéro de téléphone |
| campus | TEXT | Campus EMSI |
| niveau | TEXT | Niveau d'étude |
| sorties | TEXT | Intérêt pour les sorties |
| sociable | INTEGER | Niveau de sociabilité (1-5) |
| raison | TEXT | Motivation |
| date_inscription | TIMESTAMP | Date d'inscription |

### Accéder à la BDD

```bash
# Installer DB Browser for SQLite
# Ou utiliser sqlite3 en ligne de commande
sqlite3 farha_members.db

# Commandes SQL utiles
SELECT * FROM membres;
SELECT COUNT(*) FROM membres;
SELECT campus, COUNT(*) FROM membres GROUP BY campus;
```

## 🐛 Dépannage

### Erreur: "No module named 'flask'"
```bash
pip install Flask Flask-CORS
```

### Erreur: "Address already in use"
```bash
# Changer le port dans app.py
app.run(port=5001)
```

### Erreur CORS
Vérifier que `Flask-CORS` est installé et configuré dans `app.py`

### Base de données verrouillée
Fermer tous les programmes accédant à `farha_members.db`

## 📱 Responsive Design

L'application est entièrement responsive:
- ✅ Desktop (> 1200px)
- ✅ Tablet (768px - 1199px)
- ✅ Mobile (< 768px)

## 🎯 Prochaines Améliorations

- [ ] Système d'authentification admin
- [ ] Notifications email automatiques
- [ ] Export PDF des candidatures
- [ ] Graphiques de statistiques avancés
- [ ] Système de statut (en attente, accepté, refusé)
- [ ] Upload de photos de profil
- [ ] API pour mobile app

## 📧 Support

Pour toute question ou problème:
- Email: support@clubfarha.emsi.ma
- Discord: Club FARHA EMSI
- Instagram: @farha.emsi

## 📄 Licence

Ce projet est sous licence MIT. Libre d'utilisation pour les clubs étudiants.

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer:
1. Fork le projet
2. Créez une branche (`git checkout -b feature/amelioration`)
3. Committez vos changements (`git commit -m 'Ajout fonctionnalité'`)
4. Push vers la branche (`git push origin feature/amelioration`)
5. Ouvrez une Pull Request

---

**Développé avec ❤️ pour le Club FARHA - EMSI Casablanca**

🎉 **Rejoignez-nous là où la joie est contagieuse !** 🎉