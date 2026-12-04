"""مولّد تلقائياً — مكتبة pycountry لـ APL.

الدول والعملات واللغات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycountry، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCOUNTRY_FUNCS = {
    "دول_احذف_اكسينتس": "pycountry.remove_accents",
    "دول_جلب_فيرسيون": "pycountry.get_version",
    "دول_دب_بيانات": "pycountry.db.Data",
    "دول_دب_داتاباس": "pycountry.db.Database",
    "دول_دب_داتاباس_أضف_ينتري": "pycountry.db.Database.add_entry",
    "دول_دب_داتاباس_احذف_ينتري": "pycountry.db.Database.remove_entry",
    "دول_دب_داتاباس_جلب": "pycountry.db.Database.get",
    "دول_دب_داتاباس_لوكوب": "pycountry.db.Database.lookup",
    "دول_دب_سوبديفيسيون": "pycountry.db.Subdivision",
    "دول_دب_كاونتري": "pycountry.db.Country",
    "دول_دب_كسول_حمّل": "pycountry.db.lazy_load",
    "دول_ريساورك_فيلينام": "pycountry.resource_filename",
    "دول_سكريبتس": "pycountry.Scripts",
    "دول_سوبديفيسيون_هيرارتشي": "pycountry.SubdivisionHierarchy",
    "دول_سوبديفيسيونس": "pycountry.Subdivisions",
    "دول_سوبديفيسيونس_بارتيال_طابق": "pycountry.Subdivisions.partial_match",
    "دول_سوبديفيسيونس_جلب": "pycountry.Subdivisions.get",
    "دول_سوبديفيسيونس_سيرتش_فوزي": "pycountry.Subdivisions.search_fuzzy",
    "دول_سوبديفيسيونس_طابق": "pycountry.Subdivisions.match",
    "دول_كورينسيس": "pycountry.Currencies",
    "دول_لانجواج_فاميليس": "pycountry.LanguageFamilies",
    "دول_لانجواجيس": "pycountry.Languages",
    "دول_هيستوريك_كاونتريس": "pycountry.HistoricCountries",
    "دول_يكسيستينج_كاونتريس": "pycountry.ExistingCountries",
    "دول_يكسيستينج_كاونتريس_سيرتش_فوزي": "pycountry.ExistingCountries.search_fuzzy",
}

PYCOUNTRY_CONSTS = {
    "دول_داتاباس_DIR": "pycountry.DATABASE_DIR",
    "دول_لوكاليس_DIR": "pycountry.LOCALES_DIR",
}

IMPORT_MODULES = ['pycountry', 'pycountry.db']
IMPORT_CHECK = r"(?<![\w.])(?:pycountry)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCOUNTRY_HELP = [
    "# pycountry - الدول والعملات واللغات",
]

_PYCOUNTRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycountry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCOUNTRY_CONSTS:
        return PYCOUNTRY_CONSTS[word]
    if word in PYCOUNTRY_FUNCS:
        return PYCOUNTRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCOUNTRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCOUNTRY_TOKEN.sub(_pycountry_replace, text)
