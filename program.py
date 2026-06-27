import sys
import json
import yaml
import xml.etree.ElementTree as ET

def main():
    if len(sys.argv) != 3:
        print("Blad! Sposob uzycia: program.exe plik_wejsciowy plik_wyjsciowy")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    data = None
    
    # --- ODCZYT DANYCH ---
    try:
        if input_file.endswith('.json'):
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print("[INFO] Poprawnie wczytano plik JSON.")
            
        elif input_file.endswith('.yml') or input_file.endswith('.yaml'):
            with open(input_file, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f)
            print("[INFO] Poprawnie wczytano i zweryfikowano plik YAML.")
            
        elif input_file.endswith('.xml'):
            tree = ET.parse(input_file)
            root = tree.getroot()
            data = {}
            for child in root:
                data[child.tag] = child.text
            print("[INFO] Poprawnie wczytano i zweryfikowano plik XML.")
            
        else:
            print(f"Blad: Nieobslugiwany format pliku wejsciowego: {input_file}")
            sys.exit(1)
            
    except json.JSONDecodeError:
        print("Blad: Plik wejsciowy ma niepoprawna skladnie JSON!")
        sys.exit(1)
    except yaml.YAMLError as exc:
        print(f"Blad: Plik ma niepoprawna skladnie YAML! Szczegoly: {exc}")
        sys.exit(1)
    except ET.ParseError as exc:
        print(f"Blad: Plik ma niepoprawna skladnie XML! Szczegoly: {exc}")
        sys.exit(1)
    except Exception as e:
        print(f"Blad odczytu: {e}")
        sys.exit(1)

    # --- ZAPIS DANYCH ---
    try:
        if output_file.endswith('.json'):
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
            print(f"[INFO] Zapisano plik wyjsciowy w formacie JSON: {output_file}")
            
        elif output_file.endswith('.yml') or output_file.endswith('.yaml'):
            with open(output_file, 'w', encoding='utf-8') as f:
                yaml.dump(data, f, default_flow_style=False)
            print(f"[INFO] Zapisano plik wyjsciowy w formacie YAML: {output_file}")
            
        # TASK 7: Zapis pliku XML
        elif output_file.endswith('.xml'):
            # Tworzymy glowny element (root)
            root = ET.Element("data")
            # Przechodzimy przez slownik i tworzymy podelementy (dzieci)
            for key, value in data.items():
                child = ET.SubElement(root, str(key))
                child.text = str(value)
            
            # Tworzymy z tego drzewo i zapisujemy do pliku
            tree = ET.ElementTree(root)
            tree.write(output_file, encoding='utf-8', xml_declaration=True)
            print(f"[INFO] Zapisano plik wyjsciowy w formacie XML: {output_file}")
            
        else:
            print(f"Blad: Nieobslugiwany format pliku wyjsciowego: {output_file}")
            sys.exit(1)
            
    except Exception as e:
        print(f"Blad zapisu: {e}")
        sys.exit(1)
        
    print(f"\nSukces! Przekonwertowano dane z {input_file} na {output_file}")

if __name__ == "__main__":
    main()