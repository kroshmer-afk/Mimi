import re
def sub(p,a,b):
    s=open(p,encoding='utf-8').read(); assert a in s,(p,a); open(p,'w',encoding='utf-8').write(s.replace(a,b,1))
R='shared/mimi-runtime/src/core/'
sub(R+'services/provider/capabilities.rs','&["auto", "ja"], gemini_live','&["auto", "ja", "zh"], gemini_live')
sub(R+'services/provider/tests.rs','SourceLanguage::Automatic, SourceLanguage::Japanese]','SourceLanguage::Automatic, SourceLanguage::Japanese, SourceLanguage::Chinese]')
sub(R+'protocols/realtime/gemini_live.rs','        if target_language.raw_value() == "ar" {','        if source_language == SourceLanguage::Chinese {\n            guidance.push("The source speech is Chinese.");\n        }\n        if target_language.raw_value() == "ar" {')
for p,key in [('shared/provider-language-catalogs.json','"googleGeminiLive"'),('shared/translation-contracts.json','"googleGeminiLive-catalog"')]:
    s=open(p,encoding='utf-8').read(); i=s.index(key)
    t,n=re.subn(r'("sourceLanguages"\s*:\s*\[\s*"auto",\s*"ja")',r'\1, "zh"',s[i:],count=1); assert n==1,p
    open(p,'w',encoding='utf-8').write(s[:i]+t)
sub('src/lib/providers/providerCapabilities.ts','sourceLanguages: ["auto", "ja"]','sourceLanguages: ["auto", "ja", "zh"]')
print("OK")

# keep rustfmt happy
p=R+'services/provider/tests.rs'
sub(p,'vec![SourceLanguage::Automatic, SourceLanguage::Japanese, SourceLanguage::Chinese]','vec![\n            SourceLanguage::Automatic,\n            SourceLanguage::Japanese,\n            SourceLanguage::Chinese\n        ]')
p=R+'services/provider/capabilities.rs'
s=open(p,encoding='utf-8').read()
def wrap(m):
    i=m[1]
    args=['&["auto", "ja", "zh"]','gemini_live::LANGUAGE_CODES','16_000','false']
    return i+'catalog_capabilities(\n'+''.join(f'{i}    {a},\n' for a in args)+i+')'
s,n=re.subn(r'( *)catalog_capabilities\(&\["auto", "ja", "zh"\], gemini_live::LANGUAGE_CODES, 16_000, false\)',wrap,s); assert n==1
open(p,'w',encoding='utf-8').write(s)
print("OK")
