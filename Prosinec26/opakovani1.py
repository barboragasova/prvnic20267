jmeno = input("Zadej své jméno: ").strip().upper()
prijmeni = input("Zadej své příjmení: ").strip().upper()
trida = input("Zadej svou třídu: ").strip().upper()
cele_jmeno = f"{jmeno} {prijmeni}".upper()
skolni_login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{skolni_login}@tria-tr.cz"
pocet_pismen = len(jmeno) + len(prijmeni)   # "len()" = funkce, která počítá počet znaků v řetězci
cara = "=" * 40

print("\n" + cara)      # "\"  =   Alt + Q, "\n" znamená nový řádek

print(f"{'SKOLNI VYPIS': ^40}")    #  "^"  =   Alt + 94, ^40 znamená že bude text vycentrován na 40 znaků (mezery)

print(cara)
print(f"{'Jméno a Příjmení:':<20}{cele_jmeno}")
print(f"{'Třída:':<20}{trida}")
print(f"{'Školní Login:':<20}{skolni_login}")
print(f"{'Email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(cara)
