from database import get_connection

try:
    connection = get_connection()

    print("Koneksi ke MySQL berhasil!")

    connection.close()

except Exception as error:
    print("Koneksi gagal:", error)