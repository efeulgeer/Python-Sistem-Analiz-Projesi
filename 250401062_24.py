import json
import subprocess
from datetime import datetime

CPU_ESIGI = 50.0


def surecleri_tara(esik=CPU_ESIGI):
    sonuc = subprocess.run(
        ["ps", "aux"],
        capture_output=True,
        text=True,
        check=True
    )

    satirlar = sonuc.stdout.strip().splitlines()
    surecler = []
    uyari_sayisi = 0

    for satir in satirlar[1:]:
        parcalar = satir.split(None, 10)
        if len(parcalar) < 11:
            continue

        cpu = float(parcalar[2].replace(",", "."))
        mem = float(parcalar[3].replace(",", "."))
        esik_asildi = cpu > esik

        if esik_asildi:
            uyari_sayisi += 1
            severity = "HIGH" if cpu >= 80.0 else "MEDIUM"
            oneri = "Sureci ve bagli oldugu servisi inceleyin; gerekirse kaynak tuketimini sinirlayin veya sureci kontrol edin."
        else:
            severity = "LOW"
            oneri = "CPU kullanimi belirlenen esigin altinda; ozel bir mudahale gerekmiyor."

        surecler.append({
            "pid": int(parcalar[1]),
            "kullanici": parcalar[0],
            "cpu_yuzde": cpu,
            "mem_yuzde": mem,
            "komut": parcalar[10],
            "esik_asildi": esik_asildi,
            "durum": "ESIK_ASILDI" if esik_asildi else "NORMAL",
            "severity": severity,
            "oneri": oneri
        })

    surecler.sort(key=lambda x: x["cpu_yuzde"], reverse=True)

    return {
        "tarih": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu_esik_yuzde": esik,
        "toplam_surec": len(surecler),
        "uyari_sayisi": uyari_sayisi,
        "surecler": surecler
    }


def main():
    try:
        rapor = surecleri_tara(CPU_ESIGI)
    except subprocess.CalledProcessError as hata:
        print(f"ps aux calistirilamadi: {hata}")
        return

    with open("rapor.json", "w", encoding="utf-8") as dosya:
        json.dump(rapor, dosya, ensure_ascii=False, indent=4)

    print(f"Tamamlandi! Toplam {rapor['toplam_surec']} surec tarandi.")
    print(f"Esigi (%{CPU_ESIGI}) asan surec sayisi: {rapor['uyari_sayisi']}")
    print("Rapor 'rapor.json' dosyasina kaydedildi.")


if __name__ == "__main__":
    main()
