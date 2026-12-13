# Soal 1: Deret Fibonacci Modifikasi (rekursif)
def fibonacci_modifikasi(n):
    if n == 1:
        return 3
    if n == 2:
        return 5
    return fibonacci_modifikasi(n - 1) + fibonacci_modifikasi(n - 2)


# Soal 2: String Reversal (rekursif)
def balik_string(teks):
    if len(teks) <= 1:
        return teks
    return balik_string(teks[1:]) + teks[0]


# Program utama
print("=== Soal 1: Fibonacci Modifikasi ===")
n = int(input("Masukkan nilai n: "))
if n < 1:
    print("n harus bernilai minimal 1")
else:
    print(f"Suku ke-{n} adalah:", fibonacci_modifikasi(n))

print()
print("=== Soal 2: String Reversal ===")
kata = input("Masukkan kata/kalimat: ")
print("Hasil:", balik_string(kata))