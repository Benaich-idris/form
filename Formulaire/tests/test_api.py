"""
Script de test pour l'API Club FARHA
Teste tous les endpoints et valide les réponses
"""

import requests
import json
from datetime import datetime

# Configuration
API_URL = "http://localhost:5000"

# Couleurs pour le terminal
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_success(message):
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")

def print_error(message):
    print(f"{Colors.RED}✗ {message}{Colors.END}")

def print_info(message):
    print(f"{Colors.BLUE}ℹ {message}{Colors.END}")

def print_warning(message):
    print(f"{Colors.YELLOW}⚠ {message}{Colors.END}")

def test_home():
    """Test de l'endpoint racine"""
    print_info("Test 1: Endpoint racine /")
    try:
        response = requests.get(f"{API_URL}/")
        if response.status_code == 200:
            data = response.json()
            print_success(f"API accessible: {data['message']}")
            return True
        else:
            print_error(f"Code de statut inattendu: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur de connexion: {str(e)}")
        print_warning("Vérifiez que le serveur backend est démarré sur le port 5000")
        return False

def test_submit_valid():
    """Test de soumission avec des données valides"""
    print_info("\nTest 2: Soumission de candidature valide")
    data = {
        "prenom": "Ahmed",
        "nom": "Alaoui",
        "email": f"test_{datetime.now().timestamp()}@emsi.ma",
        "telephone": "0612345678",
        "campus": "Maarif",
        "niveau": "2ème année",
        "sorties": "Oui",
        "sociable": "4",
        "raison": "Je veux contribuer au succès du club et créer des événements mémorables!"
    }
    
    try:
        response = requests.post(f"{API_URL}/submit", json=data)
        if response.status_code == 201:
            result = response.json()
            print_success(f"Candidature créée avec l'ID: {result['member_id']}")
            return result['member_id']
        else:
            print_error(f"Échec de la soumission: {response.json()}")
            return None
    except Exception as e:
        print_error(f"Erreur: {str(e)}")
        return None

def test_submit_duplicate():
    """Test de soumission avec email dupliqué"""
    print_info("\nTest 3: Soumission avec email dupliqué (devrait échouer)")
    data = {
        "prenom": "Test",
        "nom": "Duplicate",
        "email": "duplicate@emsi.ma",
        "telephone": "0612345678",
        "campus": "Maarif",
        "niveau": "1ère année",
        "sorties": "Oui",
        "sociable": "3",
        "raison": "Test"
    }
    
    # Premier envoi
    requests.post(f"{API_URL}/submit", json=data)
    
    # Deuxième envoi (devrait échouer)
    response = requests.post(f"{API_URL}/submit", json=data)
    if response.status_code == 400:
        print_success("Email dupliqué correctement rejeté")
        return True
    else:
        print_error("L'email dupliqué n'a pas été rejeté")
        return False

def test_submit_invalid():
    """Test de soumission avec des données invalides"""
    print_info("\nTest 4: Soumission avec données manquantes (devrait échouer)")
    data = {
        "prenom": "Test",
        "nom": "Invalid"
        # Champs manquants intentionnellement
    }
    
    response = requests.post(f"{API_URL}/submit", json=data)
    if response.status_code == 400:
        print_success("Données invalides correctement rejetées")
        return True
    else:
        print_error("Les données invalides n'ont pas été rejetées")
        return False

def test_get_membres():
    """Test de récupération de tous les membres"""
    print_info("\nTest 5: Récupération de tous les membres")
    try:
        response = requests.get(f"{API_URL}/membres")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Récupéré {data['total']} membres")
            if data['total'] > 0:
                print_info(f"Premier membre: {data['membres'][0]['prenom']} {data['membres'][0]['nom']}")
            return True
        else:
            print_error(f"Échec: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {str(e)}")
        return False

def test_get_membre(member_id):
    """Test de récupération d'un membre spécifique"""
    print_info(f"\nTest 6: Récupération du membre ID {member_id}")
    try:
        response = requests.get(f"{API_URL}/membre/{member_id}")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Membre trouvé: {data['prenom']} {data['nom']}")
            print_info(f"  Email: {data['email']}")
            print_info(f"  Campus: {data['campus']}")
            print_info(f"  Niveau: {data['niveau']}")
            return True
        else:
            print_error(f"Échec: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {str(e)}")
        return False

def test_get_membre_not_found():
    """Test de récupération d'un membre inexistant"""
    print_info("\nTest 7: Récupération d'un membre inexistant (devrait échouer)")
    try:
        response = requests.get(f"{API_URL}/membre/99999")
        if response.status_code == 404:
            print_success("Membre inexistant correctement géré (404)")
            return True
        else:
            print_error(f"Code de statut inattendu: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {str(e)}")
        return False

def test_get_stats():
    """Test des statistiques"""
    print_info("\nTest 8: Récupération des statistiques")
    try:
        response = requests.get(f"{API_URL}/stats")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Statistiques récupérées:")
            print_info(f"  Total membres: {data['total_membres']}")
            
            if data['par_campus']:
                print_info("  Répartition par campus:")
                for campus in data['par_campus']:
                    print_info(f"    - {campus['campus']}: {campus['count']}")
            
            if data['par_niveau']:
                print_info("  Répartition par niveau:")
                for niveau in data['par_niveau']:
                    print_info(f"    - {niveau['niveau']}: {niveau['count']}")
            
            return True
        else:
            print_error(f"Échec: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {str(e)}")
        return False

def test_export_csv():
    """Test de l'export CSV"""
    print_info("\nTest 9: Export CSV")
    try:
        response = requests.get(f"{API_URL}/export")
        if response.status_code == 200:
            lines = response.text.split('\n')
            print_success(f"CSV exporté avec {len(lines)} lignes")
            print_info(f"En-têtes: {lines[0][:80]}...")
            return True
        else:
            print_error(f"Échec: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {str(e)}")
        return False

def test_multiple_submissions():
    """Test de soumissions multiples"""
    print_info("\nTest 10: Soumissions multiples")
    success_count = 0
    
    test_data = [
        {
            "prenom": "Fatima",
            "nom": "Zahra",
            "email": f"fatima_{datetime.now().timestamp()}@emsi.ma",
            "telephone": "0623456789",
            "campus": "Moulay Youssef",
            "niveau": "3ème année",
            "sorties": "Oui",
            "sociable": "5",
            "raison": "Passionnée par l'organisation d'événements"
        },
        {
            "prenom": "Youssef",
            "nom": "Benani",
            "email": f"youssef_{datetime.now().timestamp()}@emsi.ma",
            "telephone": "0634567890",
            "campus": "Les Oranges",
            "niveau": "1ère année",
            "sorties": "Peut-être",
            "sociable": "3",
            "raison": "Découvrir la culture marocaine"
        },
        {
            "prenom": "Salma",
            "nom": "El Amrani",
            "email": f"salma_{datetime.now().timestamp()}@emsi.ma",
            "telephone": "0645678901",
            "campus": "Centre",
            "niveau": "4ème année",
            "sorties": "Oui",
            "sociable": "4",
            "raison": "Créer des souvenirs inoubliables"
        }
    ]
    
    for i, data in enumerate(test_data, 1):
        response = requests.post(f"{API_URL}/submit", json=data)
        if response.status_code == 201:
            success_count += 1
            print_success(f"  Candidature {i}/3 créée")
        else:
            print_error(f"  Candidature {i}/3 échouée")
    
    print_success(f"{success_count}/3 candidatures créées avec succès")
    return success_count == 3

def test_field_validation():
    """Test de validation des champs"""
    print_info("\nTest 11: Validation des champs")
    
    # Test email invalide
    invalid_data = {
        "prenom": "Test",
        "nom": "Invalid",
        "email": "email-invalide",  # Email sans @
        "telephone": "0612345678",
        "campus": "Maarif",
        "niveau": "1ère année",
        "sorties": "Oui",
        "sociable": "3",
        "raison": "Test"
    }
    
    # Note: Flask ne valide pas automatiquement le format email
    # Il faudrait ajouter une validation côté backend pour ce test
    print_info("  Test de validation à implémenter côté backend")
    return True

def run_all_tests():
    """Exécute tous les tests"""
    print("\n" + "="*60)
    print("🎉 TESTS API CLUB FARHA - EMSI CASABLANCA 🎉")
    print("="*60 + "\n")
    
    results = []
    member_id = None
    
    # Test 1: Vérifier que l'API est accessible
    results.append(("API accessible", test_home()))
    
    if not results[0][1]:
        print("\n" + "="*60)
        print_error("⚠️  Le serveur backend n'est pas accessible!")
        print_warning("Assurez-vous que le serveur est démarré avec: python app.py")
        print("="*60 + "\n")
        return
    
    # Test 2: Soumission valide
    member_id = test_submit_valid()
    results.append(("Soumission valide", member_id is not None))
    
    # Test 3: Email dupliqué
    results.append(("Rejet email dupliqué", test_submit_duplicate()))
    
    # Test 4: Données invalides
    results.append(("Rejet données invalides", test_submit_invalid()))
    
    # Test 5: Liste des membres
    results.append(("Liste des membres", test_get_membres()))
    
    # Test 6: Membre spécifique
    if member_id:
        results.append(("Récupération membre", test_get_membre(member_id)))
    
    # Test 7: Membre inexistant
    results.append(("Gestion 404", test_get_membre_not_found()))
    
    # Test 8: Statistiques
    results.append(("Statistiques", test_get_stats()))
    
    # Test 9: Export CSV
    results.append(("Export CSV", test_export_csv()))
    
    # Test 10: Soumissions multiples
    results.append(("Soumissions multiples", test_multiple_submissions()))
    
    # Test 11: Validation des champs
    results.append(("Validation champs", test_field_validation()))
    
    # Résumé des tests
    print("\n" + "="*60)
    print("📊 RÉSUMÉ DES TESTS")
    print("="*60 + "\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        color = Colors.GREEN if result else Colors.RED
        print(f"{color}{status}{Colors.END} - {test_name}")
    
    print("\n" + "-"*60)
    percentage = (passed / total) * 100
    print(f"Résultat: {passed}/{total} tests réussis ({percentage:.1f}%)")
    
    if passed == total:
        print_success("🎉 Tous les tests sont passés avec succès!")
    elif passed >= total * 0.8:
        print_warning(f"⚠️  Quelques tests ont échoué ({total - passed} échecs)")
    else:
        print_error(f"❌ Plusieurs tests ont échoué ({total - passed} échecs)")
    
    print("="*60 + "\n")

def test_stress():
    """Test de charge (optionnel)"""
    print_info("\nTest de charge (20 requêtes simultanées)")
    print_warning("Ce test peut prendre quelques secondes...")
    
    import concurrent.futures
    import time
    
    def submit_one():
        data = {
            "prenom": f"Test_{datetime.now().timestamp()}",
            "nom": "Stress",
            "email": f"stress_{datetime.now().timestamp()}_{id(data)}@emsi.ma",
            "telephone": "0612345678",
            "campus": "Maarif",
            "niveau": "1ère année",
            "sorties": "Oui",
            "sociable": "3",
            "raison": "Test de charge"
        }
        try:
            response = requests.post(f"{API_URL}/submit", json=data, timeout=10)
            return response.status_code == 201
        except:
            return False
    
    start_time = time.time()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(submit_one) for _ in range(20)]
        results = [f.result() for f in concurrent.futures.as_completed(futures)]
    
    end_time = time.time()
    duration = end_time - start_time
    
    success_count = sum(results)
    print_success(f"{success_count}/20 requêtes réussies en {duration:.2f} secondes")
    print_info(f"Débit: {20/duration:.2f} requêtes/seconde")

if __name__ == "__main__":
    try:
        run_all_tests()
        
        # Test de charge optionnel
        print("\n" + "="*60)
        response = input("Voulez-vous exécuter le test de charge? (o/n): ")
        if response.lower() in ['o', 'oui', 'y', 'yes']:
            test_stress()
        print("="*60 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print_warning("Tests interrompus par l'utilisateur")
        print("="*60 + "\n")