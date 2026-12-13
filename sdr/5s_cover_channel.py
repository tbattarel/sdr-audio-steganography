import subprocess
import time
import sys

# Nom de ton script GNU Radio
script_cible = "Cover_Channel.py"

# Durée d'exécution en secondes (5 minutes * 60 secondes)
duree_secondes = 300

print(f"Lancement de {script_cible} pour {duree_secondes} secondes (5 minutes)...")

try:
    # On lance le script avec l'exécutable Python actuel
    process = subprocess.Popen([sys.executable, script_cible])

    # Le script tourne, on met ce programme en pause pendant 5 minutes
    time.sleep(duree_secondes)

    print("\nTemps écoulé (5 minutes). Arrêt du script GNU Radio en cours...")

    # Envoi du signal d'arrêt (équivalent à fermer la fenêtre ou faire Ctrl+C)
    # Ton script GNU Radio est configuré pour intercepter ce signal et s'arrêter proprement.
    process.terminate()

    # On attend maximum 10 secondes pour que GNU Radio finisse de fermer ses flux (comme le File Sink)
    process.wait(timeout=10)
    print("Programme arrêté avec succès. L'enregistrement est terminé.")

except subprocess.TimeoutExpired:
    print("Le programme a mis trop de temps à s'arrêter proprement. Fermeture forcée...")
    process.kill()
except FileNotFoundError:
    print(f"Erreur : Impossible de trouver le fichier {script_cible}.")
except KeyboardInterrupt:
    print("\nArrêt manuel détecté. Fermeture du sous-programme...")
    process.terminate()