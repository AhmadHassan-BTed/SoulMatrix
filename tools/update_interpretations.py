#!/usr/bin/env python3
"""
Excel-to-CSV Database Synchronizer for Soul Blueprint Matrix.
Author: Ahmad Hassan (B-Ted)
"""

import os
import sys
import csv
import shutil
import re
from datetime import datetime, date

try:
    import openpyxl
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
BACKUP_DIR = os.path.join(SCRIPT_DIR, "backups")


def read_xlsx_fallback(filepath):
    """Fallback XLSX reader using standard library zipfile and xml.etree."""
    import zipfile
    import xml.etree.ElementTree as ET

    sheets = {}
    with zipfile.ZipFile(filepath, 'r') as z:
        shared_strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            tree = ET.fromstring(z.read('xl/sharedStrings.xml'))
            for elem in tree.iter():
                if elem.tag.endswith('t') and elem.text is not None:
                    shared_strings.append(elem.text)

        sheet_names = {}
        if 'xl/workbook.xml' in z.namelist():
            wb_tree = ET.fromstring(z.read('xl/workbook.xml'))
            ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            for sheet in wb_tree.findall('.//s:sheet', ns):
                s_name = sheet.attrib.get('name')
                r_id = sheet.attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
                if s_name and r_id:
                    sheet_names[r_id] = s_name

        ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        sheet_files = [f for f in z.namelist() if f.startswith('xl/worksheets/sheet') and f.endswith('.xml')]
        sheet_files.sort()

        for idx, fpath in enumerate(sheet_files):
            r_id = f"rId{idx+1}"
            title = sheet_names.get(r_id, f"Sheet{idx+1}")
            sheet_tree = ET.fromstring(z.read(fpath))
            rows = []
            for row_elem in sheet_tree.findall('.//s:row', ns):
                row_vals = []
                for c_elem in row_elem.findall('s:c', ns):
                    t_attr = c_elem.attrib.get('t')
                    v_elem = c_elem.find('s:v', ns)
                    val = v_elem.text if v_elem is not None else None
                    if t_attr == 's' and val is not None and val.isdigit():
                        s_idx = int(val)
                        val = shared_strings[s_idx] if s_idx < len(shared_strings) else val
                    elif t_attr == 'inlineStr':
                        is_elem = c_elem.find('s:is', ns)
                        val = is_elem.find('s:t', ns).text if is_elem is not None else val
                    row_vals.append(val)
                rows.append(row_vals)
            sheets[title] = rows

    return sheets


def get_excel_file(data_dir):
    search_paths = [
        os.path.join(data_dir, "interpretations.xlsx"),
        os.path.join(data_dir, "Interpretations.xlsx"),
        os.path.join(data_dir, "Interpretations backup.xlsx"),
        os.path.join(data_dir, "customer_s-editited", "Interpretations backup.xlsx"),
    ]
    
    for path in search_paths:
        if os.path.isfile(path):
            return path
            
    if os.path.isdir(data_dir):
        xlsx_files = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith(".xlsx") and not f.startswith("~")]
        if xlsx_files:
            xlsx_files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            return xlsx_files[0]
        
    return None


def create_backup(csv_path, backup_dir):
    if not os.path.isfile(csv_path):
        return None
        
    os.makedirs(backup_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_name = os.path.splitext(os.path.basename(csv_path))[0]
    backup_path = os.path.join(backup_dir, f"{base_name}_backup_{timestamp}.csv")
    
    try:
        shutil.copy2(csv_path, backup_path)
        return backup_path
    except Exception as e:
        print(f"[WARNING] Could not create backup file: {e}")
        return None


def map_excel_to_csv_columns(pos, pos_meaning, excel_section, is_compat=False):
    pos = str(pos).strip()
    excel_section = str(excel_section).strip()
    
    pos_upper = pos.upper().replace(' ', '')
    is_age = pos_upper.startswith('AGE')

    if is_compat:
        mod_lower = excel_section.lower()
        if 'love' in mod_lower or 'attraction' in mod_lower or 'partner' in mod_lower:
            module = 'compat_love'
        elif 'karma' in mod_lower or 'past' in mod_lower:
            module = 'compat_karma'
        elif 'finance' in mod_lower or 'money' in mod_lower or 'niche' in mod_lower:
            module = 'compat_finance'
        elif 'forecast' in mod_lower or 'period' in mod_lower or 'event' in mod_lower:
            module = 'compat_forecast'
        else:
            module = 'compat_general'

        sec_lower = excel_section.lower()
        if 'theme' in sec_lower or 'current' in sec_lower or 'energy' in sec_lower:
            section = 'theme'
        elif 'recommend' in sec_lower or 'event' in sec_lower:
            section = 'recommendations'
        elif 'watch' in sec_lower or 'outcome' in sec_lower or 'block' in sec_lower:
            section = 'watch_out'
        else:
            section = 'meaning'

        return pos, module, section

    sec_clean = excel_section.lower().replace(' ', '_').replace('-', '_')

    if is_age or pos_upper.startswith('FORECAST'):
        module = 'forecast'
        if 'theme' in sec_clean or 'current' in sec_clean or 'energy' in sec_clean:
            section = 'theme'
        elif 'recommend' in sec_clean or 'event' in sec_clean:
            section = 'recommendations'
        elif 'watch' in sec_clean or 'outcome' in sec_clean or 'block' in sec_clean:
            section = 'watch_out'
        else:
            section = 'theme'
        return 'FORECAST', module, section

    module = 'core'
    section = 'meaning'

    if 'program' in sec_clean or 'program' in pos_upper:
        module = 'programs'
        section = sec_clean
        return pos, module, section

    if sec_clean in ['meaning', 'positive', 'shadow', 'healing', 'shadow_lessons']:
        module = 'core'
        section = sec_clean
    elif sec_clean in ['attraction', 'lesson', 'wound', 'partner']:
        module = 'relationships'
        section = sec_clean
    elif sec_clean in ['karmic', 'past_life', 'resolution']:
        module = 'karma'
        section = sec_clean
    elif sec_clean in ['money_flow', 'block', 'activation']:
        module = 'money'
        section = sec_clean
    elif sec_clean in ['life_purpose', 'gifts', 'mission']:
        module = 'purpose'
        section = sec_clean
    else:
        if any(k in sec_clean for k in ['love', 'attract', 'relat', 'partner', 'wound']):
            module = 'relationships'
            section = 'lesson'
        elif any(k in sec_clean for k in ['karm', 'past', 'resolut']):
            module = 'karma'
            section = 'karmic'
        elif any(k in sec_clean for k in ['money', 'financ', 'flow', 'activat', 'block']):
            module = 'money'
            section = 'money_flow'
        elif any(k in sec_clean for k in ['purpose', 'gift', 'missi']):
            module = 'purpose'
            section = 'life_purpose'
        else:
            module = 'core'
            section = 'meaning'

    return pos_upper, module, section


def process_single_excel(excel_file, csv_filename):
    if not os.path.isfile(excel_file):
        return False
        
    print(f"\n[INFO] Compiling Spreadsheet: {os.path.basename(excel_file)} -> {os.path.basename(csv_filename)}")
    
    loaded_sheets = {}
    if HAS_OPENPYXL:
        try:
            wb = openpyxl.load_workbook(excel_file, read_only=True, data_only=True)
            for sname in wb.sheetnames:
                ws = wb[sname]
                loaded_sheets[sname] = list(ws.iter_rows(values_only=True))
            wb.close()
        except PermissionError:
            print(f"\n[ERROR] Permission denied opening '{excel_file}'. Please CLOSE Excel.")
            return False
        except Exception as e:
            print(f"[INFO] openpyxl load failed ({e}), falling back to built-in XLSX reader...")
            loaded_sheets = read_xlsx_fallback(excel_file)
    else:
        print("[INFO] Using built-in Python XLSX reader engine...")
        try:
            loaded_sheets = read_xlsx_fallback(excel_file)
        except Exception as e:
            print(f"\n[ERROR] Failed to read Excel database '{excel_file}': {e}")
            return False

    sheet_names = list(loaded_sheets.keys())
    sheets_to_process = []
    single_sheet = "Master_Database" if "Master_Database" in sheet_names else sheet_names[0]
    sheets_to_process.append((single_sheet, False))
    
    compat_sheet = None
    if "Compatibility" in sheet_names:
        compat_sheet = "Compatibility"
    else:
        for s in sheet_names:
            if s.lower() != single_sheet.lower() and "compat" in s.lower():
                compat_sheet = s
                break
                
    if compat_sheet:
        sheets_to_process.append((compat_sheet, True))
        print(f"[INFO] Found compatibility sheet: '{compat_sheet}'")
    else:
        print("[INFO] No compatibility sheet found. Processing single DOB sheet only.")
        
    required_cols = {
        'position': ['position', 'pos', 'node'],
        'position meaning': ['position meaning', 'meaning', 'description'],
        'section': ['section', 'category', 'tab'],
        'number': ['number', 'val', 'num', 'key'],
        'interpretation text': ['interpretation text', 'text', 'content', 'interpretation']
    }
    
    backup_path = create_backup(csv_filename, BACKUP_DIR)
    if backup_path:
        print(f"[OK] Pre-existing CSV backed up to: {backup_path}")
        
    mapped_count = 0
    empty_count = 0
    invalid_rows = []
    active_positions = set()
    
    try:
        with open(csv_filename, 'w', encoding='utf-8', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['position', 'module', 'section', 'number', 'text'])
            
            for sheet_name, is_compat in sheets_to_process:
                rows = loaded_sheets.get(sheet_name, [])
                print(f"[INFO] Reading sheet: '{sheet_name}'")
                
                if not rows:
                    print(f"[WARNING] Sheet '{sheet_name}' is empty.")
                    continue
                    
                headers = [str(h).strip().lower() if h is not None else '' for h in rows[0]]
                
                col_indices = {}
                for col_key, aliases in required_cols.items():
                    found_idx = None
                    for alias in aliases:
                        if alias in headers:
                            found_idx = headers.index(alias)
                            break
                    if found_idx is None:
                        for i, h in enumerate(headers):
                            if any(alias in h for alias in aliases):
                                found_idx = i
                                break
                    if found_idx is None:
                        print(f"[ERROR] Could not find '{col_key}' column in sheet '{sheet_name}'!")
                        print(f"Current columns found: {headers}")
                        return False
                    col_indices[col_key] = found_idx
                    
                pos_idx = col_indices['position']
                meaning_idx = col_indices['position meaning']
                sec_idx = col_indices['section']
                num_idx = col_indices['number']
                text_idx = col_indices['interpretation text']
                
                for row_num, row in enumerate(rows[1:], start=2):
                    p_val = row[pos_idx] if pos_idx < len(row) else None
                    p_mean = row[meaning_idx] if meaning_idx < len(row) else None
                    sec_val = row[sec_idx] if sec_idx < len(row) else None
                    num_val = row[num_idx] if num_idx < len(row) else None
                    text_val = row[text_idx] if text_idx < len(row) else None
                    
                    if p_val is None or str(p_val).strip() == "":
                        continue
                    if text_val is None or str(text_val).strip() == "":
                        empty_count += 1
                        continue
                        
                    p_val_str = str(p_val).strip() if p_val is not None else ""
                    p_mean_str = str(p_mean).strip() if p_mean is not None else ""
                    sec_val_str = str(sec_val).strip() if sec_val is not None else ""
                    num_val_str = str(num_val).strip() if num_val is not None else ""
                    
                    is_age = p_val_str.upper().replace(' ', '').startswith('AGE')
                    has_multi_num = ('-' in num_val_str or ',' in num_val_str or ' ' in num_val_str or '-' in p_val_str or ',' in p_val_str)
                    is_program = (not is_age) and (has_multi_num or 'PROGRAM' in p_val_str.upper() or 'PROGRAM' in p_mean_str.upper() or 'PROGRAM' in sec_val_str.upper() or 'ANS' in p_val_str.upper())
                    
                    if is_program or is_age or has_multi_num:
                        if is_age:
                            try:
                                num = int(float(num_val))
                            except (ValueError, TypeError):
                                num = str(num_val).strip() if num_val is not None else ""
                        else:
                            if isinstance(num_val, (datetime, date)):
                                num_raw = f"{num_val.day}-{num_val.month}-{num_val.year % 100}"
                            else:
                                num_raw = str(num_val).strip() if num_val is not None else ""
                            
                            parts = re.split(r'[\s,-]+', num_raw)
                            norm_parts = []
                            for p in parts:
                                try:
                                    norm_parts.append(str(int(p)))
                                except ValueError:
                                    if p: norm_parts.append(p)
                            num = '-'.join(norm_parts) if norm_parts else num_raw
                    else:
                        try:
                            num = int(float(num_val))
                        except (ValueError, TypeError):
                            num_str_clean = str(num_val).strip()
                            if num_str_clean:
                                num = num_str_clean
                            else:
                                invalid_rows.append((sheet_name, row_num, num_val, p_val))
                                continue
                        
                    pos, module, section = map_excel_to_csv_columns(p_val, p_mean, sec_val, is_compat=is_compat)
                    text_clean = str(text_val).strip()
                    
                    writer.writerow([pos, module, section, num, text_clean])
                    mapped_count += 1
                    active_positions.add(pos)
                    
    except PermissionError:
        print(f"\n[ERROR] Permission denied: Could not write to '{csv_filename}'.")
        return False
    except Exception as e:
        print(f"\n[ERROR] Failed to write database '{csv_filename}': {e}")
        return False
        
    print(f"[OK] Database updated: {os.path.basename(csv_filename)} ({mapped_count} rows imported)")
    return True


def main():
    print("=" * 60)
    print("      Soul Blueprint Matrix - Excel Database Sync Tool")
    print("=" * 60)
    
    live_excel = get_excel_file(DATA_DIR)
    if not live_excel:
        print("[ERROR] Could not find any interpretations spreadsheet!")
        print(f"Please place your Excel file (e.g. interpretations.xlsx) in the '{DATA_DIR}' folder.")
        input("\nPress Enter to exit...")
        sys.exit(1)
        
    live_csv = os.path.join(DATA_DIR, "interpretations.csv")
    process_single_excel(live_excel, live_csv)
    
    # Check for Deep Dive database spreadsheet (interpretations_deep.xlsx)
    deep_excel_candidates = [
        os.path.join(DATA_DIR, "interpretations_deep.xlsx"),
        os.path.join(DATA_DIR, "Interpretations_deep.xlsx"),
        os.path.join(DATA_DIR, "interpretations_Deep.xlsx"),
    ]
    deep_excel = None
    for cand in deep_excel_candidates:
        if os.path.isfile(cand):
            deep_excel = cand
            break
            
    deep_csv = os.path.join(DATA_DIR, "interpretations_deep.csv")
    if deep_excel:
        process_single_excel(deep_excel, deep_csv)
    elif not os.path.isfile(deep_csv) and os.path.isfile(live_csv):
        shutil.copy2(live_csv, deep_csv)
        print(f"[INFO] Created baseline '{os.path.basename(deep_csv)}' from live CSV.")

    print("\n" + "=" * 60)
    print("                      SUCCESSFUL SYNC")
    print("=" * 60)
    print("Workflow ready. You can now reload your Soul Blueprint Matrix in Chrome.")
    print("=" * 60)
    
    if len(sys.argv) > 1 and sys.argv[1] == '--batch':
        pass
    else:
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
