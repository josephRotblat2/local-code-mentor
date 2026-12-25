import argparse
import sys
from pathlib import Path
from openai import APIConnectionError, OpenAI

LM_STUDIO_URL = "http://127.0.0.1:1234/v1"

SYSTEM_PROMPTS = {
    "review": (
        "Tu es un développeur senior bienveillant. Analyse le code fourni en français."
        "Structure ta réponse en trois parties courtes :"
        "1)Ce que fait le code 2) Bugs ou risques potentiels 3) 2 ou 3 améliorations concrètes."
    ),
    "explain": (
        "Tu es un formateur en programmation. Explique ce code en français."
        "Etape par étape, de manière simple et claire, pour un débutant."
    ),
}

def detect_model(client, requested_model=None):
    """Utilise le modèle indiqué, ou détecte automatiquement celui disponible dans LM Studio."""
    if requested_model:
        return requested_model
    models = client.models.list().data
    chat_models = [m.id for m in models if "embed" not in m.id.lower()]
    if not chat_models:
        raise RuntimeError("Aucun modèle détecté. Charge un modèle dans LM Studio.")
    return chat_models[0]


def analyze_file(file_path, mode, requested_model=None):
    path = Path(file_path)
    if not path.is_file():
        print(f"Erreur : le fichier '{file_path}' est introuvable.")
        sys.exit(1)

    code = path.read_text(encoding="utf-8")
    client = OpenAI(base_url=LM_STUDIO_URL, api_key="lm-studio")

    try:
        model_id = detect_model(client, requested_model)
        print(f"Analyse de {path.name} ({mode}) avec {model_id}...\n")

        stream = client.chat.completions.create(
            model=model_id,
            temperature=0.2,
            stream=True,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPTS[mode]},
                {"role": "user", "content": f"Fichier : {path.name}\n\n```\n{code}\n```"},
            ],
        )

        thinking_shown = False
        for chunk in stream:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta
            reasoning = getattr(delta, "reasoning_content", None)
            if reasoning and not thinking_shown:
                print("[Réflexion interne du modèle en cours...]\n", flush=True)
                thinking_shown = True
            if delta.content:
                print(delta.content, end="", flush=True)
        print()

    except APIConnectionError:
        print("Impossible de joindre LM Studio sur http://127.0.0.1:1234.")
        print("Vérifie que l'onglet Developer > Status est bien activé dans LM Studio.")
        sys.exit(1)
    except Exception as err:
        print(f"Une erreur est survenue : {err}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Analyse ou explique un fichier de code via un LLM local (LM Studio)."
    )
    parser.add_argument("file", help="Chemin vers le fichier de code à analyser")
    parser.add_argument(
        "--mode",
        choices=["review", "explain"],
        default="review",
        help="Mode d'analyse : 'review' (par défaut) ou 'explain'",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="Identifiant exact du modèle LM Studio (optionnel)",
    )
    args = parser.parse_args()
    analyze_file(args.file, args.mode, args.model)


if __name__ == "__main__":
    main()
