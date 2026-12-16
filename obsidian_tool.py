"""
title: Obsidian
description: Let the AI read and write notes in your Obsidian vault, and nowhere else.
version: 1.0.0
license: MIT
"""

import re
from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, Field


def _clean_filename(title: str) -> str:
    name = re.sub(r'[\\/:*?"<>|#^\[\]]', " ", title or "").strip()
    name = re.sub(r"\s+", " ", name)[:80].strip()
    return name or "Note"


class Tools:
    class Valves(BaseModel):
        vault_path: str = Field(
            default="",
            description="Full path of your Obsidian vault folder, e.g. C:\\Users\\you\\Documents\\MyVault or /home/you/MyVault",
        )
        default_folder: str = Field(
            default="From AI",
            description="Folder inside the vault where new notes go.",
        )
        allow_writing: bool = Field(
            default=True,
            description="Turn off to make the vault read-only for the AI.",
        )

    def __init__(self):
        self.valves = self.Valves()

    # ---------- internal helpers ----------

    def _vault(self) -> Path:
        raw = (self.valves.vault_path or "").strip()
        if not raw:
            raise ValueError(
                "No vault set. Open the tool settings (gear icon) and fill in 'vault_path'."
            )
        vault = Path(raw).expanduser().resolve()
        if not vault.is_dir():
            raise ValueError(f"The vault folder does not exist: {vault}")
        return vault

    def _inside_vault(self, path: str) -> Path:
        """Turn a relative path into a real one, refusing anything outside the vault."""
        vault = self._vault()
        target = (vault / (path or "").strip().lstrip("/\\")).resolve()
        if target != vault and vault not in target.parents:
            raise ValueError("This path is outside the Obsidian vault.")
        if any(part.startswith(".") for part in target.relative_to(vault).parts):
            raise ValueError("Hidden folders (.obsidian, .git, ...) are off limits.")
        return target

    def _check_write(self):
        if not self.valves.allow_writing:
            raise ValueError("Writing is turned off in the tool settings.")

    # ---------- tools the AI can call ----------

    def create_note(self, title: str, text: str, folder: str = "") -> str:
        """
        Create a new note in the user's Obsidian vault.
        Use this when the user asks to note, save or put something in Obsidian.
        :param title: Short title of the note (becomes the file name).
        :param text: Content of the note, in Markdown.
        :param folder: Folder of the vault to put the note in. Leave empty for the default folder.
        :return: The path of the new note, or an error message.
        """
        try:
            self._check_write()
            target_dir = self._inside_vault(folder or self.valves.default_folder)
            target_dir.mkdir(parents=True, exist_ok=True)
            base = f"{datetime.now():%Y-%m-%d} {_clean_filename(title)}"
            note = target_dir / f"{base}.md"
            n = 2
            while note.exists():
                note = target_dir / f"{base} ({n}).md"
                n += 1
            note.write_text((text or "").rstrip() + "\n", encoding="utf-8")
            return f"Note created: {note.relative_to(self._vault()).as_posix()}"
        except Exception as e:
            return f"Error: {e}"

    def append_to_note(self, path: str, text: str) -> str:
        """
        Add text at the end of an existing note of the Obsidian vault. Never deletes anything.
        :param path: Path of the note inside the vault, e.g. "From AI/2026-01-15 Ideas.md".
        :param text: Text to add, in Markdown.
        :return: Confirmation or error message.
        """
        try:
            self._check_write()
            note = self._inside_vault(path)
            if note.suffix.lower() != ".md" or not note.is_file():
                return "Error: this note does not exist. Use list_notes to find the right path."
            with note.open("a", encoding="utf-8") as f:
                f.write("\n" + (text or "").rstrip() + "\n")
            return f"Text added to: {note.relative_to(self._vault()).as_posix()}"
        except Exception as e:
            return f"Error: {e}"

    def read_note(self, path: str) -> str:
        """
        Read the content of a note of the Obsidian vault.
        :param path: Path of the note inside the vault, e.g. "Inbox/idea.md".
        :return: The content of the note (first 20,000 characters).
        """
        try:
            note = self._inside_vault(path)
            if note.suffix.lower() != ".md" or not note.is_file():
                return "Error: this note does not exist. Use list_notes to find the right path."
            return note.read_text(encoding="utf-8")[:20000]
        except Exception as e:
            return f"Error: {e}"

    def list_notes(self, folder: str = "", search: str = "") -> str:
        """
        List the notes of the Obsidian vault, optionally filtered by name.
        :param folder: Folder to look in. Empty = the whole vault.
        :param search: Word to look for in note names. Empty = all notes.
        :return: The list of note paths (200 at most).
        """
        try:
            vault = self._vault()
            base = self._inside_vault(folder or "")
            word = (search or "").lower()
            notes = []
            for f in sorted(base.rglob("*.md")):
                rel = f.relative_to(vault)
                if any(part.startswith(".") for part in rel.parts):
                    continue
                real = f.resolve()
                if vault not in real.parents:  # link pointing outside the vault
                    continue
                if word and word not in f.name.lower():
                    continue
                notes.append(rel.as_posix())
                if len(notes) >= 200:
                    break
            return "\n".join(notes) if notes else "No notes found."
        except Exception as e:
            return f"Error: {e}"
