import os
import json
from openai import OpenAI

def generer_script(sujet):
    """Génère un script captivant pour un Short via Groq."""
    # Initialisation du client Groq (compatible OpenAI)
    client = OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=os.environ.get("GROQ_API_KEY")
    )

    prompt = f"""Tu es un scénariste pour une chaîne YouTube de mystères et d'histoires insolites africaines nommée "Observateur Actif".
Écris un script de 50 secondes maximum sur le sujet suivant : "{sujet}".
Le script doit être captivant, avec une accroche forte dès les premières secondes, un développement intrigant et une chute mémorable.
Il doit être écrit pour être raconté à l'oral, avec un ton mystérieux et engageant.
Fournis la réponse UNIQUEMENT sous la forme d'un objet JSON valide, avec la structure exacte suivante :
{{
    "titre": "Un titre accrocheur pour la vidéo (max 100 caractères)",
    "script": "Le texte complet du script à raconter",
    "mots_cles_visuels": ["mot1", "mot2", "mot3", "mot4", "mot5", "mot6"] (Donne exactement 6 mots-clés en anglais, très descriptifs)
}}
"""

    print("🤖 Génération du script short via Groq (openai/gpt-oss-120b)...")
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.7
    )

    raw_text = response.choices[0].message.content.strip()

    # Nettoyage de sécurité si le modèle ajoute des backticks
    if raw_text.startswith("```json"):
        raw_text = raw_text[7:]
    if raw_text.startswith("```"):
        raw_text = raw_text[3:]
    if raw_text.endswith("```"):
        raw_text = raw_text[:-3]
    raw_text = raw_text.strip()

    return json.loads(raw_text)