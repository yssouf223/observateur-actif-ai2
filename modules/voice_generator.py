import os
import subprocess
from pathlib import Path

# Voix masculine française
PIPER_VOICE = "fr_FR-tom-medium"

def generer_voix(texte, chemin_sortie="output/voix.mp3"):
    """Génère un fichier audio avec Piper TTS (voix masculine, gratuite et illimitée)."""
    
    # 1. Créer le dossier pour les modèles de voix si nécessaire
    model_dir = Path.home() / ".local/share/piper-voices"
    model_dir.mkdir(parents=True, exist_ok=True)
    
    model_path = model_dir / f"{PIPER_VOICE}.onnx"
    config_path = model_dir / f"{PIPER_VOICE}.onnx.json"
    
    # 2. Télécharger le modèle et sa configuration s'ils n'existent pas encore
    if not model_path.exists() or not config_path.exists():
        print(f"📥 Téléchargement du modèle de voix {PIPER_VOICE}...")
        
        # URL du modèle
        model_url = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/tom/medium/{PIPER_VOICE}.onnx"
        # URL de la configuration
        config_url = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/tom/medium/{PIPER_VOICE}.onnx.json"
        
        subprocess.run(["wget", "-O", str(model_path), model_url], check=True)
        subprocess.run(["wget", "-O", str(config_path), config_url], check=True)
        print("✅ Modèle et configuration téléchargés.")
    
    # 3. Générer l'audio avec Piper
    # La commande utilise --output_file (ou -f) pour spécifier le fichier de sortie.
    print(f"🎙️ Génération de la voix avec Piper ({PIPER_VOICE})...")
    
    # On passe le texte via stdin pour éviter les problèmes de caractères spéciaux
    process = subprocess.run(
        ["piper", "--model", str(model_path), "--output_file", chemin_sortie],
        input=texte.encode("utf-8"),
        capture_output=True,
        check=True
    )
    
    if process.returncode == 0:
        print(f"✅ Voix off générée : {chemin_sortie}")
    else:
        print(f"❌ Erreur Piper : {process.stderr.decode()}")
        
    return chemin_sortie