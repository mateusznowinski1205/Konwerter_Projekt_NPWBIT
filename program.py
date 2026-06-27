import sys
import json

def main():
    if len(sys.argv) != 3:
        print("Blad! Sposob uzycia: program.exe plik_wejsciowy plik_wyjsciowy")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    data = None
    
    # TASK 2: Wczytywanie pliku JSON
    try:
        if input_file.endswith('.json'):
            # Otwieramy plik i parsujemy go do obiektu Pythona
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print("[INFO] Poprawnie wczytano i zweryfikowano plik JSON.")
        else:
            print(f"[INFO] Wykryto plik: {input_file} (obsluga w kolejnych zadaniach)")
            
    except json.JSONDecodeError:
        print("Blad: Plik wejsciowy ma niepoprawna skladnie JSON!")
        sys.exit(1)
    except Exception as e:
        print(f"Blad podczas odczytu pliku: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
