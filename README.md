Last updated: 2026-12-04

# مكتبة pycountry للغة APL

الدول والعملات واللغات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pycountry`.

## التثبيت

```
عمار مكتبة تحميل pycountry
```

أو من داخل مشروعك:

```apl
استورد pycountry
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pycountry`، فلازم تكون متسطبة:

```
pip install pycountry
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 25، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دول_احذف_اكسينتس` | `pycountry.remove_accents` | دالة |
| `دول_جلب_فيرسيون` | `pycountry.get_version` | دالة |
| `دول_دب_بيانات` | `pycountry.db.Data` | دالة |
| `دول_دب_داتاباس` | `pycountry.db.Database` | دالة |
| `دول_دب_داتاباس_أضف_ينتري` | `pycountry.db.Database.add_entry` | دالة |
| `دول_دب_داتاباس_احذف_ينتري` | `pycountry.db.Database.remove_entry` | دالة |
| `دول_دب_داتاباس_جلب` | `pycountry.db.Database.get` | دالة |
| `دول_دب_داتاباس_لوكوب` | `pycountry.db.Database.lookup` | دالة |
| `دول_دب_سوبديفيسيون` | `pycountry.db.Subdivision` | دالة |
| `دول_دب_كاونتري` | `pycountry.db.Country` | دالة |
| `دول_دب_كسول_حمّل` | `pycountry.db.lazy_load` | دالة |
| `دول_ريساورك_فيلينام` | `pycountry.resource_filename` | دالة |
| `دول_سكريبتس` | `pycountry.Scripts` | دالة |
| `دول_سوبديفيسيون_هيرارتشي` | `pycountry.SubdivisionHierarchy` | دالة |
| `دول_سوبديفيسيونس` | `pycountry.Subdivisions` | دالة |
| `دول_سوبديفيسيونس_بارتيال_طابق` | `pycountry.Subdivisions.partial_match` | دالة |
| `دول_سوبديفيسيونس_جلب` | `pycountry.Subdivisions.get` | دالة |
| `دول_سوبديفيسيونس_سيرتش_فوزي` | `pycountry.Subdivisions.search_fuzzy` | دالة |
| `دول_سوبديفيسيونس_طابق` | `pycountry.Subdivisions.match` | دالة |
| `دول_كورينسيس` | `pycountry.Currencies` | دالة |
| `دول_لانجواج_فاميليس` | `pycountry.LanguageFamilies` | دالة |
| `دول_لانجواجيس` | `pycountry.Languages` | دالة |
| `دول_هيستوريك_كاونتريس` | `pycountry.HistoricCountries` | دالة |
| `دول_يكسيستينج_كاونتريس` | `pycountry.ExistingCountries` | دالة |
| `دول_يكسيستينج_كاونتريس_سيرتش_فوزي` | `pycountry.ExistingCountries.search_fuzzy` | دالة |
| `دول_داتاباس_DIR` | `pycountry.DATABASE_DIR` | ثابت |
| `دول_لوكاليس_DIR` | `pycountry.LOCALES_DIR` | ثابت |
