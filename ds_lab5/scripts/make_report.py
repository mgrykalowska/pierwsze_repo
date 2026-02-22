00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000i0mport os

# katalog, w k0tórym jest ten skrypt
script_dir = os.path.dirname(os.path.abspath(__file__))

# budowa poprawnych ścieżek
input_file = os.path.join(script_dir, "..", "data", "raw.txt")
output_file = os.path.join(script_dir, "..", "data", "report.txt")

# normalizacja ścieżek
input_file = os.path.normpath(input_file)
output_file = os.path.normpath(output_file)

# czytanie danych
with open(input_file, "r", encoding="utf-8") as f:
    content = f.read()

# zapis raportu
with open(output_file, "w", encoding="utf-8") as f:
    f.write("REPORT\n")
    f.write(content)

print("Report created:", output_file)