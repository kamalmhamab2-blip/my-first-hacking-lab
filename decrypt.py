message = input("اكتب الرسالة المشفرة: ")
key = 3
result = ""
for ch in message:
    if ch.isalpha():
        base = ord('A') if ch.isupper() else ord('a')
        result += chr((ord(ch) - base - key) % 26 + base)
    else:
        result += ch
print("الرسالة الأصلية:", result)
