
import hashlib
import secrets
import hmac

from database import get_connection


def hash_password(password):
    salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return f"{salt}${hashed}"


def verify_password(password, stored_password):
    try:
        salt, saved_hash = stored_password.split("$")

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            200000
        ).hex()

        return hmac.compare_digest(new_hash, saved_hash)

    except (ValueError, AttributeError):
        return False


def authenticate_user(username, password):
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT username, password, role
                FROM users
                WHERE username = %s
                """,
                (username,)
            )

            user = cursor.fetchone()

        if user and verify_password(password, user[1]):
            return {
                "username": user[0],
                "role": user[2]
            }

        return None

    finally:
        connection.close()
