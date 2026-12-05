"""مولّد تلقائياً — مكتبة normality لـ APL.

مكتبة normality للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية normality، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NORMALITY_FUNCS = {
    "نورماليتي_باثس_ساف_فيلينام": "normality.paths.safe_filename",
    "نورماليتي_ترانسليتيراتيون_ICU_وارنينج": "normality.transliteration.ICUWarning",
    "نورماليتي_ترانسليتيراتيون_اسي_نص": "normality.transliteration.ascii_text",
    "نورماليتي_ترانسليتيراتيون_ماك_ترانس": "normality.transliteration.make_trans",
    "نورماليتي_سكريبتس_هل_لاتين": "normality.scripts.is_latin",
    "نورماليتي_سكريبتس_هل_موديرن_الفابيت": "normality.scripts.is_modern_alphabet",
    "نورماليتي_كلينينج_احذف_بيت_وردير_مارك": "normality.cleaning.remove_byte_order_mark",
    "نورماليتي_كلينينج_احذف_كونترول_تشارس": "normality.cleaning.remove_control_chars",
    "نورماليتي_كلينينج_احذف_ونساف_تشارس": "normality.cleaning.remove_unsafe_chars",
    "نورماليتي_كلينينج_اطوِ_سباسيس": "normality.cleaning.collapse_spaces",
    "نورماليتي_كلينينج_ديكومبوس_نفكد": "normality.cleaning.decompose_nfkd",
    "نورماليتي_كلينينج_ستريب_كوتيس": "normality.cleaning.strip_quotes",
    "نورماليتي_كلينينج_كاتيجوري_ريبلاك": "normality.cleaning.category_replace",
    "نورماليتي_كلينينج_كومبوس_نفك": "normality.cleaning.compose_nfc",
    "نورماليتي_كلينينج_كومبوس_نفك_2": "normality.cleaning.compose_nfkc",
    "نورماليتي_نورماليز": "normality.normalize",
    "نورماليتي_وتيل_هل_نص": "normality.util.is_text",
    "نورماليتي_ينكودينج_بريديكت_ملف_ينكودينج": "normality.encoding.predict_file_encoding",
    "نورماليتي_ينكودينج_بريديكت_ينكودينج": "normality.encoding.predict_encoding",
    "نورماليتي_ينكودينج_تيدي_نتيجة": "normality.encoding.tidy_result",
    "نورماليتي_ينكودينج_تيدي_ينكودينج": "normality.encoding.tidy_encoding",
    "نورماليتي_ينكودينج_جويس_ملف_ينكودينج": "normality.encoding.guess_file_encoding",
    "نورماليتي_ينكودينج_جويس_ينكودينج": "normality.encoding.guess_encoding",
    "نورماليتي_ينكودينج_نورماليز_نتيجة": "normality.encoding.normalize_result",
    "نورماليتي_ينكودينج_نورماليز_ينكودينج": "normality.encoding.normalize_encoding",
}

NORMALITY_CONSTS = {
    "نورماليتي_WS": "normality.WS",
    "نورماليتي_افتراضي_ينكودينج": "normality.DEFAULT_ENCODING",
    "نورماليتي_باثس_MAX_طول": "normality.paths.MAX_LENGTH",
    "نورماليتي_باثس_WS": "normality.paths.WS",
    "نورماليتي_ترانسليتيراتيون_ASCII_سكريبت": "normality.transliteration.ASCII_SCRIPT",
    "نورماليتي_سكريبتس_ABJAD": "normality.scripts.ABJAD",
    "نورماليتي_سكريبتس_CJK": "normality.scripts.CJK",
    "نورماليتي_سكريبتس_FUNKY": "normality.scripts.FUNKY",
    "نورماليتي_سكريبتس_GREEK": "normality.scripts.GREEK",
    "نورماليتي_سكريبتس_LATIN": "normality.scripts.LATIN",
    "نورماليتي_سكريبتس_ابوجيدا": "normality.scripts.ABUGIDA",
    "نورماليتي_سكريبتس_ارابيك": "normality.scripts.ARABIC",
    "نورماليتي_سكريبتس_الفابيت": "normality.scripts.ALPHABET",
    "نورماليتي_سكريبتس_سيريليك": "normality.scripts.CYRILLIC",
    "نورماليتي_سكريبتس_سيلاباري": "normality.scripts.SYLLABARY",
    "نورماليتي_سكريبتس_هانجول": "normality.scripts.HANGUL",
    "نورماليتي_سكريبتس_هيستوريك": "normality.scripts.HISTORIC",
    "نورماليتي_سكريبتس_ونكنون": "normality.scripts.UNKNOWN",
    "نورماليتي_كلينينج_WS": "normality.cleaning.WS",
    "نورماليتي_كونستانتس_WS": "normality.constants.WS",
    "نورماليتي_ينكودينج_TYPE_تشيكينج": "normality.encoding.TYPE_CHECKING",
    "نورماليتي_ينكودينج_افتراضي_ينكودينج": "normality.encoding.DEFAULT_ENCODING",
}

IMPORT_MODULES = ['normality', 'normality.cleaning', 'normality.constants', 'normality.encoding', 'normality.paths', 'normality.scripts', 'normality.slugify', 'normality.stringify', 'normality.transliteration', 'normality.util']
IMPORT_CHECK = r"(?<![\w.])(?:normality)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NORMALITY_HELP = [
    "# normality - مكتبة normality للغة APL",
]

_NORMALITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _normality_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NORMALITY_CONSTS:
        return NORMALITY_CONSTS[word]
    if word in NORMALITY_FUNCS:
        return NORMALITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NORMALITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NORMALITY_TOKEN.sub(_normality_replace, text)
