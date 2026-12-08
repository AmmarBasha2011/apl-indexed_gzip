"""مولّد تلقائياً — مكتبة indexed_gzip لـ APL.

مكتبة indexed_gzip للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية indexed_gzip، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INDEXED_GZIP_FUNCS = {
    "ينديكسيد_جزيب_ينديكسيد_جزيب_ZRAN_يرورس": "indexed_gzip.indexed_gzip.ZRAN_ERRORS",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_اقرأ_بوفير": "indexed_gzip.indexed_gzip.ReadBuffer",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_اقرأ_بوفير_ريسيز": "indexed_gzip.indexed_gzip.ReadBuffer.resize",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_دويس_نوت_يكسيست_خطأ": "indexed_gzip.indexed_gzip.DoesNotExistError",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_زران_خطأ": "indexed_gzip.indexed_gzip.ZranError",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_كرك_خطأ": "indexed_gzip.indexed_gzip.CrcError",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_نو_هاندل_خطأ": "indexed_gzip.indexed_gzip.NoHandleError",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_نوت_كوفيريد_خطأ": "indexed_gzip.indexed_gzip.NotCoveredError",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_ينديكسيد_جزيب_ملف": "indexed_gzip.indexed_gzip.IndexedGzipFile",
    "ينديكسيد_جزيب_ينديكسيد_جزيب_ينديكسيد_جزيب_ملف_بريد": "indexed_gzip.indexed_gzip.IndexedGzipFile.pread",
}

INDEXED_GZIP_CONSTS = {
    "ينديكسيد_جزيب_ينديكسيد_جزيب_PY3": "indexed_gzip.indexed_gzip.PY3",
}

IMPORT_MODULES = ['indexed_gzip', 'indexed_gzip.indexed_gzip']
IMPORT_CHECK = r"(?<![\w.])(?:indexed_gzip)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INDEXED_GZIP_HELP = [
    "# indexed_gzip - مكتبة indexed_gzip للغة APL",
]

_INDEXED_GZIP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _indexed_gzip_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INDEXED_GZIP_CONSTS:
        return INDEXED_GZIP_CONSTS[word]
    if word in INDEXED_GZIP_FUNCS:
        return INDEXED_GZIP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INDEXED_GZIP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INDEXED_GZIP_TOKEN.sub(_indexed_gzip_replace, text)
