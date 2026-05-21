import string
from password.new_password import generate_password

def test_password_characters():
    """Menguji bahwa hanya karakter yang valid yang digunakan selama pembuatan"""
    valid_characters = string.ascii_letters + string.digits + string.punctuation
    password = generate_password(100)  # Hasilkan kata sandi yang panjang untuk pengujian yang lebih andal
    for char in password:
        assert char in valid_characters

def test_password_length():
    """Menguji apakah panjang kata sandi sesuai dengan panjang yang ditentukan"""
    for length in range(1, 21): 
        assert len(generate_password(length)) == length

def test_password_randomness():
    """Menguji bahwa dua kata sandi yang dihasilkan secara berurutan berbeda"""
    password1 = generate_password(10)
    password2 = generate_password(10)
    assert password1 != password2, "Dua kata sandi yang dibuat secara berurutan tidak boleh sama."