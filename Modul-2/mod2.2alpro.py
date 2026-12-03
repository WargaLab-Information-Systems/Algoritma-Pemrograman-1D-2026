# Soal 3 - Krasny, teknisi reaktor Chernobyl
suhu = float(input("Suhu reaktor (Celcius): "))
tekanan = float(input("Tekanan gas (Bar): "))

if suhu > 1000:
    if tekanan > 50:
        status = "MELTDOWN! SEGERA EVAKUASI!"
    else:
        status = "Bahaya Suhu: Segera Turunkan Daya!"
elif suhu > 500:
    if tekanan > 30:
        status = "Tekanan Tidak Stabil"
    else:
        status = "Operasi Reaktor Normal"
else:
    status = "Reaktor Belum Cukup Panas"

pompa = "Pompa Maksimal" if suhu > 800 else "Pompa Normal"  # <<< TERNARY OPERATOR

print("\n=== MONITOR REAKTOR ===")
print(f"Suhu     : {suhu} C")
print(f"Tekanan  : {tekanan} Bar")
print(f"Status   : {status}")
print(f"Pompa    : {pompa}")