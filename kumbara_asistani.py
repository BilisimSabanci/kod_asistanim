# Kumbara Asistanı - Dinamik Döviz Karşılığı Hesaplama

tl_miktar_str = input("Kumbaraya atılan TL miktarını giriniz: ")
doviz_kuru_str = input("Güncel döviz kurunu giriniz: ")

# input() verileri varsayılan olarak str geldiğinden float tipine dönüştürülür
tl_miktari = float(tl_miktar_str)
doviz_kuru = float(doviz_kuru_str)

# Döviz karşılığı hesaplanır (TL / Kur)
doviz_karsiligi = tl_miktari / doviz_kuru
print(f"Kumbaradaki {tl_miktari:.2f} TL, {doviz_kuru:.2f} kur üzerinden "f"{doviz_karsiligi:.2f} döviz karşılığına eşittir.")
