import bcrypt


def hash_password(password: str) -> str:
    """Nhận mật khẩu gốc và trả về chuỗi mật khẩu đã được băm bằng Bcrypt kèm Salt."""
    bytes_password = password.encode("utf-8")

    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(bytes_password, salt)

    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Kiểm tra mật khẩu văn bản thuần có khớp với chuỗi đã băm hay không."""
    bytes_plain = plain_password.encode("utf-8")
    bytes_hashed = hashed_password.encode("utf-8")

    return bcrypt.checkpw(bytes_plain, bytes_hashed)


if __name__ == "__main__":
    password = "Rikkei@123"

    hashed_password = hash_password(password)

    print("=== CHUỖI MẬT KHẨU ĐÃ BĂM ===")
    print(hashed_password)

    print("\n=== KIỂM THỬ XÁC THỰC MẬT KHẨU ===")

    print(verify_password("Rikkei@123", hashed_password))

    print(verify_password("Rikkei@456", hashed_password))