import sys
import json
import yaml
import xml.etree.ElementTree as ET
import tkinter as tk
from tkinter import filedialog

# --- TUTAJ JEST CALA NASZA LOGIKA Z TASKOW 2-7 ---
def konwertuj(input_file, output_file):
    data = None

    if input_file.endswith('.json'):
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    elif input_file.endswith('.yml') or input_file.endswith('.yaml'):
        with open(input_file, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
    elif input_file.endswith('.xml'):
        tree = ET.parse(input_file)
        root = tree.getroot()
        data = {}
        for child in root:
            data[child.tag] = child.text
    else:
        raise ValueError(f"Nieobslugiwany format wejsciowy: {input_file}")

    if output_file.endswith('.json'):
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    elif output_file.endswith('.yml') or output_file.endswith('.yaml'):
        with open(output_file, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False)
    elif output_file.endswith('.xml'):
        root = ET.Element("data")
        for key, value in data.items():
            child = ET.SubElement(root, str(key))
            child.text = str(value)
        tree = ET.ElementTree(root)
        tree.write(output_file, encoding='utf-8', xml_declaration=True)
    else:
        raise ValueError(f"Nieobslugiwany format wyjsciowy: {output_file}")


# --- TASK 8: BARDZO PROSTE UI (ZAMIENNIK) ---
def uruchom_gui():
    # Tworzymy niewidzialne okno główne (żeby nie śmiecić na ekranie)
    okno = tk.Tk()
    okno.withdraw() 
    
    print("Otwieram okienko wyboru pliku...")
    # Wyskakuje standardowe okienko Windows/Linux do wybrania pliku
    input_file = filedialog.askopenfilename(title="1. Wybierz plik do konwersji")
    
    # Jeśli użytkownik kliknął 'Anuluj'
    if not input_file: 
        print("Anulowano wybór pliku.")
        sys.exit(0)
        
    print("Otwieram okienko zapisu...")
    # Wyskakuje okienko pytające, gdzie zapisać wynik
    output_file = filedialog.asksaveasfilename(title="2. Gdzie zapisać wynik i pod jaką nazwą?")
    
    if not output_file:
        print("Anulowano zapis.")
        sys.exit(0)
        
    try:
        konwertuj(input_file, output_file)
        print("Sukces! Przekonwertowano pomyślnie używając okienek UI.")
    except Exception as e:
        print(f"Blad: {e}")

def main():
    if len(sys.argv) == 3:
        try:
            konwertuj(sys.argv[1], sys.argv[2])
            print("Sukces! Przekonwertowano z poziomu terminala.")
        except Exception as e:
            print(f"Blad: {e}")
            sys.exit(1)
    else:
        uruchom_gui()

if __name__ == "__main__":
    main()