import edge_tts

async def generer_voix(texte, chemin_sortie="output/voix.mp3"):
    # La voix multilingue naturelle
    voix = "fr-FR-RemyMultilingualNeural"
    
    # ✅ On retire les modifications de vitesse et de hauteur
    # pour retrouver la voix naturelle d'origine
    communicate = edge_tts.Communicate(
        texte, 
        voice=voix
    )
    
    await communicate.save(chemin_sortie)
    return chemin_sortie