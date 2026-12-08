from math import isfinite

PROVINCES = (
    "Riau", "Jambi", "Sumatera Selatan", "Kalimantan Barat",
    "Kalimantan Tengah", "Kalimantan Selatan",
)

FIELDS = (
    ("temperature", "Suhu rata-rata (°C)", 0.1),
    ("humidity", "Kelembapan relatif (%)", 0.1),
    ("wind", "Kecepatan angin rata-rata (km/jam)", 0.1),
    ("rain_today", "Curah hujan hari itu (mm)", 0.1),
    ("rain_7", "Total hujan 7 hari terakhir (mm)", 0.1),
    ("rain_30", "Total hujan 30 hari terakhir (mm)", 0.1),
    ("dry_days", "Jumlah hari kering berturut-turut", 1),
    ("hotspots_7", "Jumlah hotspot 7 hari terakhir", 1),
)


def validate(values):
    errors = []
    for key, label, step in FIELDS:
        value = values.get(key)
        if value is None:
            errors.append(f"Isi {label}.")
        elif not isfinite(value):
            errors.append(f"Isi angka yang valid untuk {label}.")
        elif key == "humidity" and not 0 <= value <= 100:
            errors.append("Kelembapan harus antara 0 dan 100%.")
        elif key != "temperature" and value < 0:
            errors.append(f"{label} harus 0 atau lebih.")
        elif step == 1 and value != int(value):
            errors.append(f"{label} harus berupa bilangan bulat.")
    if errors:
        return errors

    if not values["rain_today"] <= values["rain_7"] <= values["rain_30"]:
        errors.append("Pastikan hujan hari itu ≤ total 7 hari ≤ total 30 hari.")
    return errors
