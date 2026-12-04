import edge_tts
import random

# ==============================================================================
# 🎙️ PROFILS DE VOIX MASCULINES (FR & MULTILINGUE UNIQUEMENT)
# ==============================================================================
# L'agent choisit au hasard parmi ces profils pour varier le rendu.
# Tous utilisent uniquement Henri ou Remy, avec des réglages différents.

PROFILS_VOIX = [
    {
        "nom": "Henri - Le classique posé",
        "voix": "fr-FR-HenriNeural",
        "rate": "-5%",
        "pitch": "-2Hz"
    },
    {
        "nom": "Henri - Le narrateur grave",
        "voix": "fr-FR-HenriNeural",
        "rate": "-10%", 
        "pitch": "-4Hz"  
    },
    {
        "nom": "Remy - L'investigateur",
        "voix": "fr-FR-RemyMultilingualNeural",
        "rate": "-5%",
        "pitch": "-2Hz"
    },
    {
        "nom": "Remy - Le conteur mystérieux",
        "voix": "fr-FR-RemyMultilingualNeural",
        "rate": "-12%", 
        "pitch": "-3Hz"
    }
]

async def generer_voix(texte, chemin_sortie="output/voix.mp3"):
    """Choisit un profil de voix au hasard et génère l'audio."""
    
    # 🎲 L'agent fait son choix parmi les profils disponibles
    profil = random.choice(PROFILS_VOIX)
    
    print(f"🎙️ L'agent a sélectionné le profil : {profil['nom']}")
    
    # Génération de l'audio avec les réglages du profil
    communicate = edge_tts.Communicate(
        texte, 
        voice=profil["voix"],
        rate=profil["rate"],
        pitch=profil["pitch"]
    )
    
    await communicate.save(chemin_sortie)
    return chemin_sortie