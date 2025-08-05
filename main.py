import os
import hashlib
import pandas as pd

# === KONFIGURACJA ===
folder_path = "sciezka/do/folderu"  # <- Podaj swoją ścieżkę
output_folder = os.path.join(folder_path, "output")
wartosc_kol1 = "WARTOSC1"
wartosc_kol2 = "WARTOSC2"

# Tworzymy folder wyjściowy jeśli nie istnieje
os.makedirs(output_folder, exist_ok=True)

# Lista plików .txt w folderze
txt_files = [f for f in os.listdir(folder_path) if f.endswith(".txt")]

# === MAPA PLIKÓW (JSON jako dict) ===
file_map = {
    "stara_nazwa_1.txt": "plik1.csv",
    "stara_nazwa_2.txt": "plik2.csv",
    # Dodaj więcej ręcznie jeśli potrzeba
}

for filename in txt_files:
    if filename not in file_map:
        print(f"⚠️  Pomijam plik '{filename}' – brak wpisu w mapie.")
        continue

    file_path = os.path.join(folder_path, filename)
    df = pd.read_csv(file_path, sep=";", dtype=str)  # Wczytanie danych jako stringi

    # Łączenie wszystkich kolumn w jeden ciąg dla każdego wiersza
    concatenated = df.astype(str).agg("".join, axis=1)

    # Tworzenie kolumny id jako SHA256
    df["id"] = concatenated.apply(lambda x: hashlib.sha256(x.encode()).hexdigest())

    # Sprawdzenie unikalności ID
    if df["id"].is_unique:
        print(f"Plik '{filename}': Wszystkie ID są unikalne.")
    else:
        print(f"Plik '{filename}': ❗ UWAGA - Znaleziono duplikaty ID!")

    # Dodanie dodatkowych kolumn
    df["kol1"] = wartosc_kol1
    df["kol2"] = wartosc_kol2

    # Pobierz nową nazwę pliku z mapy
    output_filename = file_map[filename]
    output_path = os.path.join(output_folder, output_filename)

    # Zapis do CSV
    df.to_csv(output_path, index=False, sep=";")
    print(f"✅ Plik zapisany jako: {output_path}")

print("✅ Przetwarzanie zakończone.")
