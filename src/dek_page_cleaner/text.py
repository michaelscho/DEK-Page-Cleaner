import os
import json
import unicodedata
from lxml import etree
from collections import Counter

DEFAULT_REPLACEMENTS = {"ſ": "s", "⁊": "et"}

def get_xml_namespace(root):
    ns = root.nsmap.get(None)
    return {'p': ns} if ns else {}

def load_replacements_from_file(filepath):
    if not os.path.exists(filepath):
        print(f"[INFO] Erstelle Standard-Config '{filepath}'...")
        save_replacements_to_file(filepath, DEFAULT_REPLACEMENTS)
        return DEFAULT_REPLACEMENTS
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"[ERROR] JSON Fehler: {e}")
        return {}

def save_replacements_to_file(filepath, rules):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(rules, f, indent=4, ensure_ascii=False)

def analyze_characters(folder_path):
    print(f"--- Starte Zeichen-Inventur in: {folder_path} ---")
    files = [f for f in os.listdir(folder_path) if f.endswith('.xml')]
    char_counter = Counter()
    
    for filename in files:
        try:
            parser = etree.XMLParser(remove_blank_text=True)
            tree = etree.parse(os.path.join(folder_path, filename), parser)
            root = tree.getroot()
            ns_map = get_xml_namespace(root)
            text_nodes = root.xpath("//p:Unicode" if ns_map else "//Unicode", namespaces=ns_map)
            for node in text_nodes:
                if node.text: char_counter.update(node.text)
        except Exception: pass

    special_chars = [(c, n) for c, n in char_counter.items() if not (c.isalnum() and c.isascii())]
    special_chars.sort(key=lambda x: x[1], reverse=True)
    
    print(f"\n{'Char':^6} | {'Hex':^8} | {'Anz':^6} | {'Name'}")
    print("-" * 60)
    for char, count in special_chars:
        try: name = unicodedata.name(char)
        except: name = "UNKNOWN"
        display = char.replace('\n', '\\n').replace(' ', '[SPC]')
        print(f"   {display:^6} | U+{ord(char):04X} | {count:^6} | {name}")

def normalize_text(folder_path, replacement_map):
    print(f"--- Wende Ersetzungen an ---")
    if not replacement_map: return
    files = [f for f in os.listdir(folder_path) if f.endswith('.xml')]
    changes = 0
    for filename in files:
        f_path = os.path.join(folder_path, filename)
        modified = False
        try:
            parser = etree.XMLParser(remove_blank_text=True)
            tree = etree.parse(f_path, parser)
            root = tree.getroot()
            ns_map = get_xml_namespace(root)
            nodes = root.xpath("//p:Unicode" if ns_map else "//Unicode", namespaces=ns_map)
            for node in nodes:
                if not node.text: continue
                new_text = node.text
                for old, new in replacement_map.items():
                    if old in new_text: new_text = new_text.replace(old, new)
                if new_text != node.text:
                    node.text = new_text
                    modified = True
                    changes += 1
            if modified: tree.write(f_path, pretty_print=True, xml_declaration=True, encoding="UTF-8")
        except Exception: pass
    print(f"Fertig. {changes} Änderungen.")