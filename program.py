import sys
import json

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
        else:
            print(f"[INFO] Odczyt dla formatu {input_file} (wkrotce obslugiwany)")
            # Atrapa danych, zeby program mial co zapisac w Task 3
            data = {"status": "sukces", "wiadomosc": "Zapis testowy dziala!"}
            
    except json.JSONDecodeError:
        print("Blad: Plik wejsciowy ma niepoprawna skladnie JSON!")
        sys.exit(1)
    except Exception as e:
        print(f"Blad odczytu: {e}")
        sys.exit(1)

    # --- ZAPIS DANYCH (TASK 3) ---
    try:
        if output_file.endswith('.json'):
            # Flaga 'w' otwiera plik do zapisu (nadpisuje stary lub tworzy nowy)
            with open(output_file, 'w', encoding='utf-8') as f:
                # dump zrzuca nasz obiekt z pamieci do pliku, a indent=4 robi ladne odstepy
                json.dump(data, f, indent=4)
            print(f"[INFO] Zapisano plik wyjsciowy w formacie JSON: {output_file}")
            
        else:
            print(f"[INFO] Zapis dla formatu {output_file} (wkrotce obslugiwany)")
            
    except Exception as e:
        print(f"Blad zapisu: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
