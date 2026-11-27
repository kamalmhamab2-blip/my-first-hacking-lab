import string

password = input("اكتب كلمة سر للتجربة (ما تكتب كلمة سرك الحقيقية): ")

length = len(password)
has_lower = any(c.islower() for c in password)
has_upper = any(c.isupper() for c in password)
has_digit = any(c.isdigit() for c in password)
has_symbol = any(c in string.punctuation for c in password)

charset = 0
if has_lower: charset += 26
if has_upper: charset += 26
if has_digit: charset += 10
if has_symbol: charset += 32

tries = charset ** length
per_second = 1000000000
seconds = tries / per_second

print(f"\nطول كلمة السر: {length}")
print(f"عدد الاحتمالات: {tries}")
if seconds < 1:
    print("النتيجة: بتتكسر في أقل من ثانية! ضعيفة شديد ❌")
elif seconds < 60:
    print(f"النتيجة: بتتكسر في {seconds:.1f} ثانية ❌")
elif seconds < 3600:
    print(f"النتيجة: بتتكسر في {seconds/60:.1f} دقيقة ⚠️")
elif seconds < 86400:
    print(f"النتيجة: بتتكسر في {seconds/3600:.1f} ساعة ⚠️")
else:
    print(f"النتيجة: بتتكسر في {seconds/86400:.1f} يوم - قوية ✅")
