"""Verify every calculation for MATH 01: Number Bases & Modular Arithmetic."""

def check(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"[{status}] {label}: got={got!r} expected={expected!r}")
    assert got == expected, label

def to_base(n, b):
    if n == 0:
        return "0"
    s = ""
    while n:
        s = str(n % b) + s
        n //= b
    return s

# --- conversions ---
check("11001_2 -> dec", int("11001", 2), 25)
check("2025 -> bin", bin(2025)[2:], "11111101001")
check("2AF_16 -> dec", int("2AF", 16), 687)
check("280 -> base9", to_base(280, 9), "341")
check("341_9 -> dec", 3 * 81 + 4 * 9 + 1, 280)
check("1101_2 + 1011_2", bin(0b1101 + 0b1011)[2:], "11000")  # 13+11=24
check("110_2 x 11_2", bin(0b110 * 0b11)[2:], "10010")
check("777_8 + 1 (octal)", oct(0o777 + 1)[2:], "1000")
# 0.375 = 1/4 + 1/8 = 0.011_2
f, bits = 0.375, ""
for _ in range(8):
    f *= 2
    b = int(f)
    bits += str(b)
    f -= b
check("0.375 -> binary bits", bits[:3], "011")

# --- modular arithmetic ---
check("2^50 mod 7", pow(2, 50, 7), 4)
check("3^100 mod 5", pow(3, 100, 5), 1)
check("100 mod 7", 100 % 7, 2)   # Wed + 2 = Friday
check("200 mod 7", 200 % 7, 4)   # Mon + 4 = Friday
check("11010_2 -> dec", int("11010", 2), 26)
check("27_8 -> dec", int("27", 8), 23)
check("11011_2 -> dec", int("11011", 2), 27)
check("31_4 -> dec", int("31", 4), 13)
check("21_5 -> dec (11 in base 5)", int("21", 5), 11)
check("1023 -> bin ones", bin(1023)[2:], "1" * 10)
check("1+2+4+...+512", sum(2**i for i in range(10)), 1023)
check("3x=1 (mod 7) -> x", [x for x in range(7) if 3 * x % 7 == 1][0], 5)

# --- worked example numbers used in HTML ---
# WE2: 1011011_2 -> dec
check("1011011_2 -> dec", int("1011011", 2), 91)
# WE3: 4E5_16 -> dec
check("4E5_16 -> dec", int("4E5", 16), 1253)
# WE5: remainder 7^100 mod 9
check("7^100 mod 9", pow(7, 100, 9), 7)
# WE6: 456_8 + 357_8
check("456_8 + 357_8 (dec sum)", 0o456 + 0o357, 302 + 239)  # 541 dec
check("541 -> octal", oct(541)[2:], "1035")
# distractor values for MCQs
check("2025 bin distractor 11111001001_2", int("11111001001", 2), None) if False else None
print("2025 bin:", bin(2025)[2:], "| wrong variant 11111001001 =", int("11111001001", 2))
print("hex distractor: 2AF_16 =", int("2AF", 16), "| A2F_16 =", int("A2F", 16), "| 2F A? 2A1_16 =", int("2A1", 16))
print("2^50 mod 7 =", pow(2, 50, 7), "| 2^49 mod 7 =", pow(2, 49, 7), "| 2^51 mod 7 =", pow(2, 51, 7))
print("3^100 mod 5 =", pow(3, 100, 5), "| 3^99 mod 5 =", pow(3, 99, 5))
print("10110_2+1101_2:", bin(0b10110 + 0b1101)[2:])
print("12_16 -> dec:", int("12", 16))
print("0.F_16 -> dec:", 15 / 16)

print("\nAll MATH-01 verifications passed.")