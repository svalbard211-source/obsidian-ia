"""Quick self-test. Run: python tests/test_obsidian_tool.py  (needs: pip install pydantic)"""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from obsidian_tool import Tools  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as tmp:
        vault = Path(tmp) / "Vault"
        vault.mkdir()
        (vault / ".obsidian").mkdir()
        (vault / ".obsidian" / "app.json").write_text("{}")
        (Path(tmp) / "secret.md").write_text("outside")

        t = Tools()
        assert "No vault set" in t.list_notes()

        t.valves.vault_path = str(vault)
        r = t.create_note("My idea: test?", "Hello")
        assert r.startswith("Note created: From AI/"), r
        path = r.split(": ", 1)[1]
        assert t.read_note(path) == "Hello\n"
        assert "Text added" in t.append_to_note(path, "World")
        assert t.read_note(path) == "Hello\n\nWorld\n"
        assert "(2)" in t.create_note("My idea: test?", "again")
        assert path in t.list_notes(search="idea")

        assert t.read_note("../secret.md").startswith("Error")
        assert t.read_note(".obsidian/app.json").startswith("Error")
        assert t.create_note("x", "y", folder="../escape").startswith("Error")
        assert t.append_to_note("missing.md", "y").startswith("Error")

        t.valves.allow_writing = False
        assert t.create_note("x", "y").startswith("Error")
        assert t.read_note(path).startswith("Hello")
    print("All tests passed.")


if __name__ == "__main__":
    main()
