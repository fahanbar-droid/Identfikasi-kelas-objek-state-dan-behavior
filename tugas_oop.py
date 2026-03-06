# ================================================================
# TUGAS OOP - Kelas, Objek, State, dan Behavior
# ================================================================


# ----------------------------------------------------------------
# SOAL 1 & 2 — Kelas Restaurant
# ----------------------------------------------------------------
# Kelas   : Restaurant
# State   : restaurant_name, cuisine_type
# Behavior: __init__(), describe_restaurant(), open_restaurant()
# ----------------------------------------------------------------

class Restaurant:
    """Kelas yang merepresentasikan sebuah restoran."""

    def __init__(self, restaurant_name, cuisine_type):
        """Menginisialisasi atribut nama restoran dan jenis masakan."""
        self.restaurant_name = restaurant_name  # STATE
        self.cuisine_type    = cuisine_type     # STATE

    def describe_restaurant(self):              # BEHAVIOR
        """Mencetak informasi ringkasan restoran."""
        print(f"  Nama Restoran : {self.restaurant_name}")
        print(f"  Jenis Masakan : {self.cuisine_type}")

    def open_restaurant(self):                  # BEHAVIOR
        """Mencetak pesan bahwa restoran sedang buka."""
        print(f"  {self.restaurant_name} sedang BUKA. Selamat datang!")


# ── SOAL 1 ── Satu instance + cetak atribut + panggil metode ──
print("=" * 55)
print("  SOAL 1 — Instance Tunggal Restaurant")
print("=" * 55)

restaurant = Restaurant("Warung Pak Budi", "Masakan Padang")  # OBJEK

# Cetak atribut secara terpisah
print(f"\n  {restaurant.restaurant_name}")
print(f"  {restaurant.cuisine_type}")

# Panggil kedua metode
print()
restaurant.describe_restaurant()
print()
restaurant.open_restaurant()


# ── SOAL 2 ── Tiga instance berbeda + panggil describe_restaurant() ──
print("\n" + "=" * 55)
print("  SOAL 2 — Tiga Instance Restaurant")
print("=" * 55)

restoran1 = Restaurant("Sate Khas Senayan",    "Masakan Jawa")    # OBJEK
restoran2 = Restaurant("Pizza Palace",          "Masakan Italia")  # OBJEK
restoran3 = Restaurant("Sakura Japanese Resto", "Masakan Jepang")  # OBJEK

print("\n  --- Restoran 1 ---")
restoran1.describe_restaurant()

print("\n  --- Restoran 2 ---")
restoran2.describe_restaurant()

print("\n  --- Restoran 3 ---")
restoran3.describe_restaurant()


# ----------------------------------------------------------------
# SOAL 3 — Kelas User
# ----------------------------------------------------------------
# Kelas   : User
# State   : first_name, last_name, username, email, age, city
# Behavior: __init__(), describe_user(), greet_user()
# ----------------------------------------------------------------

class User:
    """Kelas yang merepresentasikan seorang pengguna."""

    def __init__(self, first_name, last_name, username, email, age, city):
        """Menginisialisasi atribut profil pengguna."""
        self.first_name = first_name  # STATE
        self.last_name  = last_name   # STATE
        self.username   = username    # STATE
        self.email      = email       # STATE
        self.age        = age         # STATE
        self.city       = city        # STATE

    def describe_user(self):          # BEHAVIOR
        """Mencetak ringkasan informasi pengguna."""
        print(f"  Nama Lengkap : {self.first_name} {self.last_name}")
        print(f"  Username     : {self.username}")
        print(f"  Email        : {self.email}")
        print(f"  Usia         : {self.age} tahun")
        print(f"  Kota         : {self.city}")

    def greet_user(self):             # BEHAVIOR
        """Mencetak salam pribadi kepada pengguna."""
        print(f"  Halo, {self.first_name} {self.last_name}!"
              f" Selamat datang kembali, @{self.username}!")


# ── SOAL 3 ── Tiga instance User + panggil kedua metode ──
print("\n" + "=" * 55)
print("  SOAL 3 — Instance User")
print("=" * 55)

user1 = User("Andi",  "Saputra", "andi_sptr", "andi@email.com",  22, "Jakarta")   # OBJEK
user2 = User("Budi",  "Santoso", "budi_cool", "budi@email.com",  25, "Bandung")   # OBJEK
user3 = User("Citra", "Dewi",    "citra_d",   "citra@email.com", 20, "Surabaya")  # OBJEK

for i, user in enumerate([user1, user2, user3], start=1):
    print(f"\n  --- User {i} ---")
    user.describe_user()
    print()
    user.greet_user()

print("\n" + "=" * 55)
