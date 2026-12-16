# Obsidian pour IA

**Français** · [English](README.en.md)

Un outil qui permet à ton IA de **lire et d'écrire des notes dans ton coffre Obsidian**, sans jamais pouvoir sortir de ce dossier.

Tu dis « Note cette idée dans Obsidian » ou « Qu'est-ce que j'ai écrit sur mon projet de voyage ? », et l'IA le fait.

Il se branche sur [Open WebUI](https://github.com/open-webui/open-webui), une interface de discussion gratuite qui tourne sur ton ordinateur et marche avec ChatGPT, Claude, Gemini, Mistral ou des IA locales.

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

1. Dans Open WebUI, va dans **Espace de travail → Outils**, clique sur **+**, efface le code d'exemple et colle tout le contenu du fichier [`obsidian_tool.py`](obsidian_tool.py). Clique sur **Enregistrer**.
2. Clique sur l'icône **roue dentée** de l'outil et remplis **vault_path** avec le chemin de ton coffre, par exemple `C:\Users\toi\Documents\MonCoffre`. Enregistre.
3. Dans une discussion, active l'outil **Obsidian** (bouton **+** ou icône d'outils sous la zone de message). C'est prêt.

Si Open WebUI tourne dans Docker, il ne voit pas tes dossiers par défaut. Ajoute ton coffre au lancement avec `-v "/chemin/de/ton/coffre:/vault"`, puis mets `/vault` dans **vault_path**.

Astuce : si l'IA n'utilise pas l'outil, ouvre les réglages du modèle et règle **Appel de fonctions** sur **Natif**.

## Réglages

| Réglage | Rôle | Par défaut |
|---|---|---|
| `vault_path` | Chemin du coffre Obsidian | vide (obligatoire) |
| `default_folder` | Dossier des nouvelles notes | `From AI` |
| `allow_writing` | Autoriser l'écriture | oui |

## Tu utilises Claude Desktop plutôt qu'Open WebUI ?

Pas besoin de cet outil : le serveur officiel « filesystem » fait la même chose. Dans Claude Desktop, ouvre **Réglages → Développeur → Modifier la configuration** et colle :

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
python tests/test_obsidian_tool.py
```

## Licence

[MIT](LICENSE) : libre d'utilisation, de modification et de partage.
