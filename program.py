import sys

def main():
    # Sprawdzamy, czy uzytkownik podal dokladnie dwa argumenty (wejscie i wyjscie)
    if len(sys.argv) != 3:
        print("Blad! Sposob uzycia: program.exe plik_wejsciowy plik_wyjsciowy")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    # Tutaj w przyszlosci znajdzie sie zmienna przechowujaca dane
    data = None
    
    print(f"[INFO] Przygotowano do konwersji z {input_file} na {output_file}")

if __name__ == "__main__":
    main()
