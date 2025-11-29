import os
import argparse
import json
from . import layout as lp
from . import text as tp

# Standard-Name für die Config im Zielordner
CONFIG_FILENAME = "replacements.json"

def run():
    parser = argparse.ArgumentParser(description="DEK PageXML Cleaning Pipeline")
    parser.add_argument("folder", nargs="?", default=".", help="Pfad zum Ordner mit den XML-Dateien")
    args = parser.parse_args()

    data_dir = os.path.abspath(args.folder)
    config_path = os.path.join(data_dir, CONFIG_FILENAME)

    if not os.path.exists(data_dir):
        print(f"[ERROR] Ordner nicht gefunden: {data_dir}")
        return

    # Regeln aus JSON laden
    current_rules = tp.load_replacements_from_file(config_path)

    while True:
        print(f"\n--- ESCRIPTORIUM CLEANER ---")
        print(f"Arbeitsverzeichnis: {data_dir}")
        print(f"Config Datei:       {CONFIG_FILENAME} ({len(current_rules)} Regeln)")
        print("-" * 40)
        print("1. [LAYOUT] Analyse (Leere Regionen finden)")
        print("2. [LAYOUT] Clean (Leere Regionen löschen)")
        print("3. [TEXT]   Analyse (Zeichen-Inventar)")
        print("4. [TEXT]   Normalisieren (Regeln anwenden)")
        print("5. [CONFIG] Regeln neu laden")
        print("q. Beenden")
        
        choice = input("Wahl: ")
        
        if choice == '1': 
            lp.analyze_regions(data_dir)
        elif choice == '2': 
            if input("Backup vorhanden? (j/n): ") == 'j': 
                lp.clean_empty_regions(data_dir)
        elif choice == '3': 
            tp.analyze_characters(data_dir)
        elif choice == '4':
            print("Regeln:", json.dumps(current_rules, ensure_ascii=False))
            if input("Starten? (j/n): ") == 'j': 
                tp.normalize_text(data_dir, current_rules)
        elif choice == '5':
            current_rules = tp.load_replacements_from_file(config_path)
        elif choice == 'q': 
            break

def main():
    try:
        run()
    except KeyboardInterrupt:
        print("\nAbbruch durch Benutzer.")