# Obsidian pour IA

**Parlez à vos notes Obsidian.**

Votre IA enregistre, lit et cherche dans votre coffre. Elle ne peut rien toucher en dehors, et ne supprime jamais rien.

> **Vous :** Note cette idée dans Obsidian : une revue de la semaine chaque dimanche soir.
> **IA :** C'est fait. J'ai créé *From AI/2026-01-15 Revue de la semaine.md*.
>
> **Vous :** Qu'est-ce que j'ai écrit sur mon voyage au Japon ?
> **IA :** Vous avez 3 notes là-dessus. La plus récente liste Kyoto, Nara et...

Marche dans [Open WebUI](https://github.com/open-webui/open-webui), l'appli de discussion gratuite qui fait tourner des IA locales ou ChatGPT, Claude, Gemini et Mistral.

## Installer

1. Dans Open WebUI : **Workspace → Tools → +**. Collez le contenu de [`obsidian_tool.py`](obsidian_tool.py), enregistrez.
2. Cliquez sur la roue dentée de l'outil et mettez le dossier de votre coffre dans **vault_path**.
3. Dans une discussion, activez l'outil **Obsidian**. C'est prêt.

## Pourquoi ça plaît

- **Il suffit de demander.** Écrire, compléter, lire ou retrouver une note, en mots simples.
- **Sûr par principe.** Limité à votre coffre, dossiers cachés interdits, mode lecture seule si vous voulez.
- **N'importe quelle IA.** Locale et gratuite avec Ollama, ou votre IA en ligne préférée.

## En savoir plus

[Guide complet](docs/GUIDE.fr.md) : Docker, réglages, Claude Desktop, tests.

Licence MIT.

[English version](README.md)
