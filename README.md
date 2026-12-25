# Local Code Mentor

Un outil CLI en Python qui analyse et explique des fichiers de code 100 % en local grâce à **LM Studio** et **Qwen3.5 9B** (sans envoyer de code dans le cloud).

## Fonctionnalités
- Mode `review` : résumé du code, détection de bugs potentiels et pistes d'amélioration.
- Mode `explain` : explication pédagogique ligne par ligne.
- Affichage des réponses en temps réel (streaming).

## Prérequis
- Python 3.9+
- [LM Studio](https://lmstudio.ai/) avec un modèle chargé (testé avec `Qwen3.5 9B`) et le serveur local activé (`http://127.0.0.1:1234`).

## Installation
```bash
git clone [https://github.com/TON-PSEUDO/local-code-mentor.git](https://github.com/TON-PSEUDO/local-code-mentor.git)
cd local-code-mentor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Exemples d'utilisation :
```bash
# Faire une revue du code
python3 mentor.py mentor.py --mode review

# Obtenir une explication pedagogique
python3 mentor.py mentor.py --mode explain --model qwen/qwen3.5-9b
```
