import os
import json
import shutil
from datetime import datetime

MODS_DIR = "mods"
GAME_FILES_DIR = "game_files"
ACTIVE_FILES_DIR = "active_files"
LOG_FILE = "loader.log"


def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")


def load_mod_metadata(mod_path):
    meta_file = os.path.join(mod_path, "mod.json")
    if not os.path.exists(meta_file):
        raise Exception("mod.json ontbreekt")

    with open(meta_file, "r") as f:
        return json.load(f)


def apply_mod_files(mod_files_path):
    for root, _, files in os.walk(mod_files_path):
        for file in files:
            source_file = os.path.join(root, file)

            relative_path = os.path.relpath(source_file, mod_files_path)
            target_file = os.path.join(ACTIVE_FILES_DIR, relative_path)

            os.makedirs(os.path.dirname(target_file), exist_ok=True)
            shutil.copy2(source_file, target_file)

            log(f"Bestand vervangen: {relative_path}")


def load_mod(mod_name):
    mod_path = os.path.join(MODS_DIR, mod_name)
    files_path = os.path.join(mod_path, "files")

    log(f"Mod laden: {mod_name}")

    metadata = load_mod_metadata(mod_path)
    log(f"Naam: {metadata.get('name')} | Versie: {metadata.get('version')}")

    if not os.path.exists(files_path):
        log("Geen files-map gevonden, mod overgeslagen")
        return

    apply_mod_files(files_path)
    log(f"Mod '{mod_name}' succesvol geladen")


def main():
    log("=== RDR2 Python Mod Loader gestart ===")

    os.makedirs(ACTIVE_FILES_DIR, exist_ok=True)

    if not os.path.exists(MODS_DIR):
        log("Geen mods-map gevonden")
        return

    for mod_name in os.listdir(MODS_DIR):
        mod_path = os.path.join(MODS_DIR, mod_name)
        if os.path.isdir(mod_path):
            try:
                load_mod(mod_name)
            except Exception as e:
                log(f"Fout bij mod '{mod_name}': {e}")

    log("=== Mod loading voltooid ===")


if __name__ == "__main__":
    main()
