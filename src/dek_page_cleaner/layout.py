import os
from lxml import etree
from collections import defaultdict

def get_xml_namespace(root):
    ns = root.nsmap.get(None)
    return {'p': ns} if ns else {}

def analyze_regions(folder_path):
    print(f"--- Starte Regionen-Analyse in: {folder_path} ---")
    files = [f for f in os.listdir(folder_path) if f.endswith('.xml')]
    stats = defaultdict(lambda: {'total': 0, 'empty': 0, 'examples': []})
    
    for filename in files:
        try:
            parser = etree.XMLParser(remove_blank_text=True)
            tree = etree.parse(os.path.join(folder_path, filename), parser)
            root = tree.getroot()
            ns_map = get_xml_namespace(root)
            
            regions = root.xpath("//p:TextRegion" if ns_map else "//TextRegion", namespaces=ns_map)
            for region in regions:
                r_type = region.get('type', 'undefined')
                r_custom = region.get('custom', '')
                full_label = f"Type: {r_type} | Custom: {r_custom}" if r_custom else f"Type: {r_type}"
                
                has_lines = bool(region.xpath(".//p:TextLine" if ns_map else ".//TextLine", namespaces=ns_map))
                
                stats[full_label]['total'] += 1
                if not has_lines:
                    stats[full_label]['empty'] += 1
                    if len(stats[full_label]['examples']) < 3: stats[full_label]['examples'].append(filename)
        except Exception as e: print(f"[ERROR] {filename}: {e}")

    print(f"\n{'REGION TYP':<60} | {'TOT':<5} | {'LEER (DEL)':<10}")
    print("-" * 80)
    for label, data in sorted(stats.items()):
        print(f"{label:<60} | {data['total']:<5} | {data['empty']:<10}")
        if data['empty']: print(f"   Bsp: {', '.join(data['examples'])}")

def clean_empty_regions(folder_path):
    print(f"--- Lösche leere Regionen in: {folder_path} ---")
    files = [f for f in os.listdir(folder_path) if f.endswith('.xml')]
    deleted = 0
    for filename in files:
        f_path = os.path.join(folder_path, filename)
        try:
            parser = etree.XMLParser(remove_blank_text=True)
            tree = etree.parse(f_path, parser)
            root = tree.getroot()
            ns_map = get_xml_namespace(root)
            empty = root.xpath("//p:TextRegion[not(p:TextLine)]" if ns_map else "//TextRegion[not(TextLine)]", namespaces=ns_map)
            if empty:
                for r in empty: r.getparent().remove(r)
                tree.write(f_path, pretty_print=True, xml_declaration=True, encoding="UTF-8")
                deleted += len(empty)
        except Exception: pass
    print(f"Fertig. {deleted} Regionen gelöscht.")