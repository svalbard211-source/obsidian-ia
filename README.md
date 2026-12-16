# Obsidian pour IA

**Français** · [English](README.en.md)

Un outil qui permet à ton IA de **lire et d'écrire des notes dans ton coffre Obsidian**, sans jamais pouvoir sortir de ce dossier.

Tu dis « Note cette idée dans Obsidian » ou « Qu'est-ce que j'ai écrit sur mon projet de voyage ? », et l'IA le fait.

Il se branche sur [Open WebUI](https://github.com/open-webui/open-webui), une interface de discussion gratuite qui tourne sur ton ordinateur. Elle marche avec des IA locales (gratuites, via Ollama) ou avec ChatGPT, Claude, Gemini et Mistral par **clé API** (payée à l'usage, différente d'un abonnement classique).

## Ce que l'IA peut faire

| Action | Exemple de demande |
|---|---|
| Créer une note | « Note ma liste de courses dans Obsidian » |
| Ajouter à une note | « Ajoute ça à la fin de ma note Idées » |
| Lire une note | « Relis ma note sur le budget et résume-la » |
| Chercher des notes | « Quelles notes parlent de vacances ? » |

Les nouvelles notes vont dans un dossier « From AI » de ton coffre (modifiable), avec la date dans le nom. L'outil ne supprime jamais rien.

## Sécurité

- L'IA ne voit que ton coffre. Tout chemin qui en sort est refusé.
- Les dossiers cachés (`.obsidian`, `.git`) sont interdits.
- Un interrupteur dans les réglages met le coffre en lecture seule.

## Installation (2 minutes)

1. Dans Open WebUI, va dans **Espace de travail → Outils**, clique sur **+**. Donne le nom **Obsidian** (et l'identifiant `obsidian` s'il est demandé), efface le code d'exemple et colle tout le contenu du fichier [`obsidian_tool.py`](obsidian_tool.py). Clique sur **Enregistrer**.
2. Clique sur l'icône **roue dentée** de l'outil et remplis **vault_path** avec le chemin de ton coffre, par exemple `C:\Users\toi\Documents\MonCoffre` (Windows) ou `/Users/toi/MonCoffre` (Mac). Enregistre.
3. Dans une discussion, active l'outil **Obsidian** (bouton **+** ou icône d'outils sous la zone de message). C'est prêt.

Si Open WebUI tourne dans Docker, il ne voit pas tes dossiers par défaut. Il faut recréer le conteneur en y ajoutant ton coffre (tes discussions sont gardées dans le volume `open-webui`) :

```
docker rm -f open-webui
docker run -d -p 3000:8080 -v open-webui:/app/backend/data -v "/chemin/de/ton/coffre:/vault" --name open-webui ghcr.io/open-webui/open-webui:main
```

Puis mets `/vault` dans **vault_path**.

Astuce : si l'IA n'utilise pas l'outil, ouvre les réglages du modèle et règle **Appel de fonctions** sur **Natif**.

## Réglages

| Réglage | Rôle | Par défaut |
|---|---|---|
| `vault_path` | Chemin du coffre Obsidian | vide (obligatoire) |
| `default_folder` | Dossier des nouvelles notes | `From AI` |
| `allow_writing` | Autoriser l'écriture | oui |

## Tu utilises Claude Desktop plutôt qu'Open WebUI ?

Pas besoin de cet outil : le serveur officiel « filesystem » fait la même chose. Dans Claude Desktop, ouvre **Réglages → Développeur → Modifier la configuration**. Si le fichier est vide, colle ce qui suit ; s'il contient déjà `"mcpServers"`, ajoute seulement le bloc `"obsidian"` à l'intérieur. Sur Windows, chaque `\` du chemin doit être doublé, comme dans l'exemple.

```json
{
  "mcpServers": {
    "obsidian": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "C:\\Users\\toi\\Documents\\MonCoffre"]
    }
  }
}
```

Il faut [Node.js](https://nodejs.org) installé. Redémarre Claude Desktop. Attention : ce serveur peut aussi lire les dossiers cachés du coffre.

## Vérifier que tout marche (facultatif)

```
pip install pydantic
python3 tests/test_obsidian_tool.py   (python sur Windows)
```

## Licence

[MIT](LICENSE) : libre d'utilisation, de modification et de partage.
