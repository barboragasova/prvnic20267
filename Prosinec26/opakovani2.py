
levy_kelimek = input("Co je v levém kelímku: ").strip()
pravy_kelimek = input("Co je v pravém kelímku: ").strip()

print(f"\nPřed výměnou: Levý kelímek: {levy_kelimek}, Pravý kelímek: {pravy_kelimek}")

levy_kelimek, pravy_kelimek = pravy_kelimek, levy_kelimek

print(f"Po výměně: V levém kelímku je nyní {levy_kelimek} a v pravém kelímku {pravy_kelimek}")