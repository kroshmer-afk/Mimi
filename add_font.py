import os, urllib.request

URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsansarabic/"
assets = "android/app/src/main/assets/fonts"
os.makedirs(assets, exist_ok=True)
for name in ("IBMPlexSansArabic-Medium.ttf", "OFL.txt"):
    urllib.request.urlretrieve(URL + name, f"{assets}/{name}")

path = "android/app/src/main/java/app/yuxino/mimi/android/captions/CaptionTypography.kt"
code = open(path, encoding="utf-8").read()
old = 'translation.typeface = Typeface.create("sans-serif-medium", Typeface.NORMAL)\n'
new = '''val subtitleFont = runCatching {
            Typeface.createFromAsset(translation.context.assets, "fonts/IBMPlexSansArabic-Medium.ttf")
        }.getOrDefault(Typeface.create("sans-serif-medium", Typeface.NORMAL))
        translation.typeface = subtitleFont
        source.typeface = subtitleFont
'''
assert code.count(old) == 1, "unexpected file, nothing changed"
open(path, "w", encoding="utf-8").write(code.replace(old, new))
print("OK")
