from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import sqlite3
from datetime import datetime
import os
from config import config
from dotenv import load_dotenv

app = Flask(__name__)
app.config.from_object(config['development'])
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-prod')
load_dotenv()
CORS(app)  # Pour permettre les requêtes depuis votre frontend
# Configuration de la base de données
DATABASE = 'farha_members.db'

def init_db():
    """Initialise la base de données"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS membres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prenom TEXT NOT NULL,
            nom TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            telephone TEXT NOT NULL,
            campus TEXT NOT NULL,
            niveau TEXT NOT NULL,
            sorties TEXT NOT NULL,
            sociable INTEGER NOT NULL,
            raison TEXT,
            date_inscription TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def get_db_connection():
    """Crée une connexion à la base de données"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def home():
    return jsonify({
        "message": "API Backend Club FARHA",
        "endpoints": {
            "/submit": "POST - Soumettre une candidature",
            "/membres": "GET - Voir tous les membres",
            "/membre/<id>": "GET - Voir un membre spécifique"
        }
    })

@app.route('/submit', methods=['POST'])
def submit_form():
    """Endpoint pour soumettre le formulaire"""
    try:
        data = request.get_json() if request.is_json else request.form
        
        # Validation des données
        required_fields = ['prenom', 'nom', 'email', 'telephone', 'campus', 'niveau', 'sorties', 'sociable']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({"error": f"Le champ {field} est requis"}), 400
        
        # Insertion dans la base de données
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO membres (prenom, nom, email, telephone, campus, niveau, sorties, sociable, raison)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['prenom'],
                data['nom'],
                data['email'],
                data['telephone'],
                data['campus'],
                data['niveau'],
                data['sorties'],
                int(data['sociable']),
                data.get('raison', '')
            ))
            conn.commit()
            member_id = cursor.lastrowid
            
            return jsonify({
                "success": True,
                "message": "Candidature soumise avec succès! 🎉",
                "member_id": member_id
            }), 201
            
        except sqlite3.IntegrityError:
            return jsonify({
                "error": "Cet email est déjà enregistré"
            }), 400
        finally:
            conn.close()
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/membres', methods=['GET'])
def get_membres():
    """Récupère tous les membres"""
    conn = get_db_connection()
    membres = conn.execute('SELECT * FROM membres ORDER BY date_inscription DESC').fetchall()
    conn.close()
    
    membres_list = []
    for membre in membres:
        membres_list.append({
            "id": membre['id'],
            "prenom": membre['prenom'],
            "nom": membre['nom'],
            "email": membre['email'],
            "telephone": membre['telephone'],
            "campus": membre['campus'],
            "niveau": membre['niveau'],
            "sorties": membre['sorties'],
            "sociable": membre['sociable'],
            "raison": membre['raison'],
            "date_inscription": membre['date_inscription']
        })
    
    return jsonify({"membres": membres_list, "total": len(membres_list)})

@app.route('/membre/<int:id>', methods=['GET'])
def get_membre(id):
    """Récupère un membre spécifique"""
    conn = get_db_connection()
    membre = conn.execute('SELECT * FROM membres WHERE id = ?', (id,)).fetchone()
    conn.close()
    
    if membre is None:
        return jsonify({"error": "Membre non trouvé"}), 404
    
    return jsonify({
        "id": membre['id'],
        "prenom": membre['prenom'],
        "nom": membre['nom'],
        "email": membre['email'],
        "telephone": membre['telephone'],
        "campus": membre['campus'],
        "niveau": membre['niveau'],
        "sorties": membre['sorties'],
        "sociable": membre['sociable'],
        "raison": membre['raison'],
        "date_inscription": membre['date_inscription']
    })

@app.route('/stats', methods=['GET'])
def get_stats():
    """Statistiques sur les membres"""
    conn = get_db_connection()
    
    total = conn.execute('SELECT COUNT(*) as count FROM membres').fetchone()['count']
    par_campus = conn.execute('SELECT campus, COUNT(*) as count FROM membres GROUP BY campus').fetchall()
    par_niveau = conn.execute('SELECT niveau, COUNT(*) as count FROM membres GROUP BY niveau').fetchall()
    
    conn.close()
    
    return jsonify({
        "total_membres": total,
        "par_campus": [{"campus": row['campus'], "count": row['count']} for row in par_campus],
        "par_niveau": [{"niveau": row['niveau'], "count": row['count']} for row in par_niveau]
    })

@app.route('/export', methods=['GET'])
def export_csv():
    """Exporte les données en CSV"""
    conn = get_db_connection()
    membres = conn.execute('SELECT * FROM membres ORDER BY date_inscription DESC').fetchall()
    conn.close()
    
    import csv
    from io import StringIO
    
    output = StringIO()
    writer = csv.writer(output)
    
    # En-têtes
    writer.writerow(['ID', 'Prénom', 'Nom', 'Email', 'Téléphone', 'Campus', 'Niveau', 
                     'Sorties', 'Sociabilité', 'Raison', 'Date Inscription'])
    
    # Données
    for membre in membres:
        writer.writerow([
            membre['id'], membre['prenom'], membre['nom'], membre['email'],
            membre['telephone'], membre['campus'], membre['niveau'],
            membre['sorties'], membre['sociable'], membre['raison'],
            membre['date_inscription']
        ])
    
    output.seek(0)
    return output.getvalue(), 200, {
        'Content-Type': 'text/csv',
        'Content-Disposition': 'attachment; filename=membres_farha.csv'
    }

if __name__ == '__main__':
    init_db()
    print("🎉 Serveur Backend Club FARHA démarré!")
    print("📊 Base de données initialisée")
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)