import time

print("=== محاكي كسر كلمة السر ===")
print("جرب كلمة سر ضعيفة عشان تشوف كيف بتتكسر")
print("مثال جرب: 123456 او password او qwerty")
print()

target = input("اكتب كلمة سر للتجربة: ")

# أشهر كلمات السر في العالم - دي بيستخدمها الهاكرز
common = ["123456", "password", "123456789", "12345", "12345678",
"qwerty", "1234567", "111111", "1234567890", "123123",
"abc123", "1234", "password1", "iloveyou", "123456789",
"admin", "letmein", "welcome", "monkey", "dragon",
"123456a", "sunshine", "princess", "football", "000000"]

print(f"\nبحاول أكسر: {'*' * len(target)}")
print("بجرب أشهر كلمات السر...")

start = time.time()
found = False

for i, guess in enumerate(common, 1):
    print(f"محاولة {i}: {guess}")
    time.sleep(0.2)
    if guess == target:
        elapsed = time.time() - start
        print(f"\n💀 اتكسرت! كلمة سرك هي: {target}")
        print(f"أخدت مني {elapsed:.1f} ثانية بس و {i} محاولة!")
        print("نصيحة: لو كلمة سرك في القائمة دي، غيرها هسي!")
        found = True
        break

if not found:
    print(f"\n✅ ما قدرت أكسرها بالقاموس!")
    print("دي علامة كويسة - كلمة سرك ما من المشهورات")
    print("لكن لو كانت قصيرة، هجوم القوة الغاشمة ممكن يكسرها")
