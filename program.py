import sys
import json
import yaml  # Importujemy biblioteke dodana w Task 0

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
            
        # TASK 4: Wczytywanie pliku YAML
        elif input_file.endswith('.yml') or input_file.endswith('.yaml'):
            with open(input_file, 'r', encoding='utf-8') as f:
                # safe_load odczytuje i jednoczesnie weryfikuje poprawnosc skladni
                data = yaml.safe_load(f)
            print("[INFO] Poprawnie wczytano i zweryfikowano plik YAML.")
            
        else:
            print(f"[INFO] Odczyt dla formatu {input_file} (wkrotce obslugiwany)")
            data = {"status": "sukces", "wiadomosc": "Zapis testowy dziala!"}
            
    except json.JSONDecodeError:
        print("Blad: Plik wejsciowy ma niepoprawna skladnie JSON!")
        sys.exit(1)
    except yaml.YAMLError as exc:
        # Przechwytywanie bledu, jesli uzytkownik popsuje plik YAML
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
            
        else:
            print(f"[INFO] Zapis dla formatu {output_file} (wkrotce obslugiwany)")
            
    except Exception as e:
        print(f"Blad zapisu: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()