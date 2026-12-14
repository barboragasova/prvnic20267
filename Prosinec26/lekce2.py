vek = int(input("Zadej věk: "))

if not (0 <= vek <= 150):
    print("Neplatný věk.")
else:
    if vek <= 6:
        kategorie = "Předškolák"
        zakladni_cena = 0.0
    elif vek <= 18:
        kategorie = "Student"
        zakladni_cena = 50.0
    elif vek < 66:
        kategorie = "Dospělý"
        zakladni_cena = 250.0
    else:
        kategorie = "Senior"
        zakladni_cena = 100.0
karta = input("Máte slevovou kartu? (ano/ne): ").strip().upper()
cena_po_sleve = zakladni_cena * 0.8 if karta == "ano" else zakladni_cena

print(f"Vaše kategorie: {kategorie}")
print(f"Základní cena: {zakladni_cena:.2f} Kč")
print(f"Cena po slevě: {cena_po_sleve:.2f} Kč")