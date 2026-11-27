from PIL import Image
from PIL.ExifTags import TAGS
import os

print("=== كاشف معلومات الصور ===")
path = input("اكتب اسم الصورة (مثال: photo.jpg): ")

if not os.path.exists(path):
    print("الصورة ما لقيتها! اتأكد من الاسم")
else:
    img = Image.open(path)
    print(f"\nاسم الملف: {path}")
    print(f"نوع الصورة: {img.format}")
    print(f"المقاس: {img.size[0]} x {img.size[1]}")

    exif = img.getexif()
    if not exif:
        print("\n✅ مافي معلومات مخفية - الصورة نظيفة و آمنة للمشاركة")
    else:
        print("\n⚠️ لقيت معلومات مخفية:")
        for tag_id, value in exif.items():
            tag = TAGS.get(tag_id, tag_id)
            # ما نطبع حاجات طويلة شديد
            if tag not in ['MakerNote', 'UserComment']:
                print(f"- {tag}: {value}")
        print("\nنصيحة: ما تنشر صورة فيها GPS!")
