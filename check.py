password = input("اكتب كلمة السر عشان نفحصها: ")
score = 0
if len(password) >= 8:
    score += 1
    print("[+] الطول تمام")
else:
    print("[-] قصيرة شديد!")
if any(c.isupper() for c in password):
    score += 1
    print("[+] فيها حروف كبيرة")
else:
    print("[-] ما فيها حروف كبيرة")
if any(c.islower() for c in password):
    score += 1
    print("[+] فيها حروف صغيرة")
else:
    print("[-] ما فيها حروف صغيرة")
if any(c.isdigit() for c in password):
    score += 1
    print("[+] فيها ارقام")
else:
    print("[-] ما فيها ارقام")
if any(c in "!@#$%^&*()_+-=" for c in password):
    score += 1
    print("[+] فيها رموز خاصة")
else:
    print("[-] ما فيها رموز خاصة")
print(f"النتيجة: {score}/5")
if score == 5:
    print("قوية جدا")
elif score >= 3:
    print("متوسطة")
else:
    print("ضعيفة جدا!")
