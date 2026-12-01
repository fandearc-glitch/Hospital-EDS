
from getpass import getpass

from database import get_connection
from auth import hash_password


print("=== PEMBUATAN AKUN HOSPITAL EDS ===")

username = input("Masukkan username: ").strip()
password = getpass("Masukkan password: ")
role = input(
    "Masukkan role (admin/petugas/pimpinan): "
).strip().lower()

if not username or not password:
    print("Username dan password wajib diisi.")

elif role not in ["admin", "petugas", "pimpinan", "user"]:
    print("Role tidak valid.")

else:
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO users (username, password, role)
                VALUES (%s, %s, %s)
                """,
                (username, hash_password(password), role)
            )

        connection.commit()
        print("Akun berhasil dibuat!")

    except Exception as e:
        connection.rollback()
        print("Gagal membuat akun:", e)

    finally:
        connection.close()
