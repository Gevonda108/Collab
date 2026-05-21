def generate_password(panjang_password):
    """Menghasilkan kata sandi acak dengan panjang yang ditentukan berdasarkan string abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()."""
    import random
    import string

    karakter_valid = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(karakter_valid) for _ in range(panjang_password))
    return password
    

def main():
    panjang_password = int(input("Masukkan panjang kata sandi yang diinginkan: "))
    password_baru = generate_password(panjang_password)
    print("Kata sandi baru:", password_baru)

if __name__ == "__main__":
    main()