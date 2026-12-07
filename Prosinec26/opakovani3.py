celkovy_cas = 7384
hodina = celkovy_cas // 3600
zbytek_po_hodinach = celkovy_cas % 3600
cas_hh_mm_ss = f"{hodina:02}:{zbytek_po_hodinach // 60:02}:{zbytek_po_hodinach % 60:02}"

print(f"7384 odpovídá: {hodina} hod, {zbytek_po_hodinach // 60} min a {zbytek_po_hodinach % 60} s")
print(f"Digitální formát času: {cas_hh_mm_ss}")