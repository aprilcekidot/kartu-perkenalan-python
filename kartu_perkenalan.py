# Kartu Perkenalan Digital (versi interaktif)

print("Isi data dirimu ya!")
name = input("Nama: ")
age = int(input("Umur: "))
hobby = input("Hobi: ")
favorite_color = input("Warna favorit: ")
current_year = 2026

birth_year = current_year - age
age_in_months = age * 12
age_in_days = age * 365

print()
print("=" * 30)
print("     KARTU PERKENALAN")
print("=" * 30)
print(f"Nama           : {name}")
print(f"Umur           : {age} tahun")
print(f"Tahun lahir    : {birth_year}")
print(f"Hobi           : {hobby}")
print(f"Warna favorit  : {favorite_color}")
print("-" * 30)
print(f"Sudah hidup sekitar {age_in_months} bulan")
print(f"atau {age_in_days} hari!")
print("=" * 30)
