import os

while True:
    print()
    print("=" * 35)
    print("   🔐 MY FIRST HACKING LAB 🔐")
    print("=" * 35)
    print("1. مولد كلمات سر")
    print("2. فاحص قوة كلمة السر")
    print("3. فاحص المنافذ")
    print("4. تشفير رسالة")
    print("5. فك تشفير رسالة")
    print("6. حاسبة زمن كسر كلمة السر")
    print("7. كاشف معلومات الصور")
    print("8. محاكي كسر كلمة السر")
    print("9. كاشف روابط التصيد")
    print("0. خروج")
    print("=" * 35)

    choice = input("اختار رقم: ")

    files = {
        "1": "gen.py",
        "2": "check.py",
        "3": "scan.py",
        "4": "encrypt.py",
        "5": "decrypt.py",
        "6": "crack_time.py",
        "7": "exif.py",
        "8": "cracker.py",
        "9": "phishing.py",
    }

    if choice == "0":
        print("باي باي يا هاكر! 👋")
        break
    elif choice in files:
        print()
        os.system(f"python {files[choice]}")
    else:
        print("رقم غلط! جرب تاني")
