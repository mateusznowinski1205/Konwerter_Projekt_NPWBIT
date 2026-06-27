import sys
import json
import yaml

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
            
        else:
            print(f"[INFO] Odczyt dla formatu {input_file} (wkrotce obslugiwany)")
            data = {"status": "sukces", "wiadomosc": "Konwersja testowa dziala!"}
            
    except json.JSONDecodeError:
        print("Blad: Plik wejsciowy ma niepoprawna skladnie JSON!")
        sys.exit(1)
    except yaml.YAMLError as exc:
        print(f"Blad: Plik ma niepoprawna skladnie YAML! Szczegoly: {exc}")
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
            
        # TASK 5: Zapis pliku YAML
        elif output_file.endswith('.yml') or output_file.endswith('.yaml'):
            with open(output_file, 'w', encoding='utf-8') as f:
                # default_flow_style=False wymusza "klasyczny" wyglad YAML (nowe linie, wciecia)
                yaml.dump(data, f, default_flow_style=False)
            print(f"[INFO] Zapisano plik wyjsciowy w formacie YAML: {output_file}")
            
        else:
            print(f"[INFO] Zapis dla formatu {output_file} (wkrotce obslugiwany)")
            
    except Exception as e:
        print(f"Blad zapisu: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()