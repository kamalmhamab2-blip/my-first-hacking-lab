print("=== كاشف روابط التصيد ===")
print("بنفحص الرابط و بنوريك لو مشبوه ولا آمن")
print()

url = input("الصق الرابط هنا: ").strip().lower()

score = 0
reasons = []

# 1 - ما فيه https
if not url.startswith("https://"):
    score += 2
    reasons.append("ما فيه https - غير مشفر")

# 2 - فيه @
if "@" in url:
    score += 3
    reasons.append("فيه @ - علامة خداع مشهورة")

# 3 - فيه ارقام بدل اسم موقع (IP)
import re
if re.search(r"\d+\.\d+\.\d+\.\d+", url):
    score += 3
    reasons.append("بيستعمل رقم IP بدل اسم الموقع")

# 4 - كلمات مشبوهة
suspicious = ["login", "verify", "free", "gift", "win", "secure", "update", "confirm"]
for word in suspicious:
    if word in url:
        score += 1
        reasons.append(f"فيه كلمة مشبوهة: {word}")

# 5 - دومينات مزيفة مشهورة
fakes = ["faceb00k", "g00gle", "paypa1", "amaz0n", "instagran", "facebok"]
for fake in fakes:
    if fake in url:
        score += 4
        reasons.append(f"دومين مزيف: {fake}")

# 6 - نقاط كتيرة = سب دومينات كتيرة
if url.count(".") > 3:
    score += 2
    reasons.append("نقاط كتيرة - ممكن يكون رابط مزيف")

# 7 - طويل شديد
if len(url) > 75:
    score += 1
    reasons.append("الرابط طويل شديد")

print()
print(f"الرابط: {url}")
print(f"نقاط الخطر: {score} / 10")
print()

if reasons:
    print("ليه مشبوه؟")
    for r in reasons:
        print(f" - {r}")
    print()

if score >= 5:
    print("🔴 خطر! ما تدوس على الرابط ده")
elif score >= 2:
    print("🟡 انتبه! الرابط مشبوه شوية")
else:
    print("🟢 شكلو آمن")
