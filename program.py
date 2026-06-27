import sys
import json
import yaml
import xml.etree.ElementTree as ET
import tkinter as tk
from tkinter import filedialog
import threading  # Dodajemy biblioteke do wielowatkowosci (Task 9)

# --- LOGIKA KONWERSJI (TASK 2-7) ---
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


# --- TASK 8 i 9: PROSTE UI ORAZ WIELOWATKOWOSC ---
def uruchom_gui():
    okno = tk.Tk()
    okno.withdraw() 
    
    print("Otwieram okienko wyboru pliku...")
    input_file = filedialog.askopenfilename(title="1. Wybierz plik do konwersji")
    
    if not input_file: 
        print("Anulowano wybor pliku.")
        sys.exit(0)
        
    print("Otwieram okienko zapisu...")
    output_file = filedialog.asksaveasfilename(title="2. Gdzie zapisac wynik?")
    
    if not output_file:
        print("Anulowano zapis.")
        sys.exit(0)
        
    # --- TASK 9: Definiujemy to, co ma sie zrobic w tle ---
    def zadanie_w_tle():
        try:
            konwertuj(input_file, output_file)
            print("\n[WATEK W TLE] Sukces! Konwersja asynchroniczna zakonczona.")
        except Exception as e:
            print(f"\n[WATEK W TLE] Blad: {e}")

    # --- TASK 9: Uruchamiamy watek w tle ---
    print("Uruchamiam nowy watek pracujacy w tle...")
    watek = threading.Thread(target=zadanie_w_tle)
    watek.start()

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