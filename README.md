Last updated: 2026-12-05

# مكتبة normality للغة APL

مكتبة normality للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `normality`.

## التثبيت

```
عمار مكتبة تحميل normality
```

أو من داخل مشروعك:

```apl
استورد normality
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `normality`، فلازم تكون متسطبة:

```
pip install normality
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 25، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نورماليتي_باثس_ساف_فيلينام` | `normality.paths.safe_filename` | دالة |
| `نورماليتي_ترانسليتيراتيون_ICU_وارنينج` | `normality.transliteration.ICUWarning` | دالة |
| `نورماليتي_ترانسليتيراتيون_اسي_نص` | `normality.transliteration.ascii_text` | دالة |
| `نورماليتي_ترانسليتيراتيون_ماك_ترانس` | `normality.transliteration.make_trans` | دالة |
| `نورماليتي_سكريبتس_هل_لاتين` | `normality.scripts.is_latin` | دالة |
| `نورماليتي_سكريبتس_هل_موديرن_الفابيت` | `normality.scripts.is_modern_alphabet` | دالة |
| `نورماليتي_كلينينج_احذف_بيت_وردير_مارك` | `normality.cleaning.remove_byte_order_mark` | دالة |
| `نورماليتي_كلينينج_احذف_كونترول_تشارس` | `normality.cleaning.remove_control_chars` | دالة |
| `نورماليتي_كلينينج_احذف_ونساف_تشارس` | `normality.cleaning.remove_unsafe_chars` | دالة |
| `نورماليتي_كلينينج_اطوِ_سباسيس` | `normality.cleaning.collapse_spaces` | دالة |
| `نورماليتي_كلينينج_ديكومبوس_نفكد` | `normality.cleaning.decompose_nfkd` | دالة |
| `نورماليتي_كلينينج_ستريب_كوتيس` | `normality.cleaning.strip_quotes` | دالة |
| `نورماليتي_كلينينج_كاتيجوري_ريبلاك` | `normality.cleaning.category_replace` | دالة |
| `نورماليتي_كلينينج_كومبوس_نفك` | `normality.cleaning.compose_nfc` | دالة |
| `نورماليتي_كلينينج_كومبوس_نفك_2` | `normality.cleaning.compose_nfkc` | دالة |
| `نورماليتي_نورماليز` | `normality.normalize` | دالة |
| `نورماليتي_وتيل_هل_نص` | `normality.util.is_text` | دالة |
| `نورماليتي_ينكودينج_بريديكت_ملف_ينكودينج` | `normality.encoding.predict_file_encoding` | دالة |
| `نورماليتي_ينكودينج_بريديكت_ينكودينج` | `normality.encoding.predict_encoding` | دالة |
| `نورماليتي_ينكودينج_تيدي_نتيجة` | `normality.encoding.tidy_result` | دالة |
| `نورماليتي_ينكودينج_تيدي_ينكودينج` | `normality.encoding.tidy_encoding` | دالة |
| `نورماليتي_ينكودينج_جويس_ملف_ينكودينج` | `normality.encoding.guess_file_encoding` | دالة |
| `نورماليتي_ينكودينج_جويس_ينكودينج` | `normality.encoding.guess_encoding` | دالة |
| `نورماليتي_ينكودينج_نورماليز_نتيجة` | `normality.encoding.normalize_result` | دالة |
| `نورماليتي_ينكودينج_نورماليز_ينكودينج` | `normality.encoding.normalize_encoding` | دالة |
| `نورماليتي_WS` | `normality.WS` | ثابت |
| `نورماليتي_افتراضي_ينكودينج` | `normality.DEFAULT_ENCODING` | ثابت |
| `نورماليتي_باثس_MAX_طول` | `normality.paths.MAX_LENGTH` | ثابت |
| `نورماليتي_باثس_WS` | `normality.paths.WS` | ثابت |
| `نورماليتي_ترانسليتيراتيون_ASCII_سكريبت` | `normality.transliteration.ASCII_SCRIPT` | ثابت |
| `نورماليتي_سكريبتس_ABJAD` | `normality.scripts.ABJAD` | ثابت |
| `نورماليتي_سكريبتس_CJK` | `normality.scripts.CJK` | ثابت |
| `نورماليتي_سكريبتس_FUNKY` | `normality.scripts.FUNKY` | ثابت |
| `نورماليتي_سكريبتس_GREEK` | `normality.scripts.GREEK` | ثابت |
| `نورماليتي_سكريبتس_LATIN` | `normality.scripts.LATIN` | ثابت |
| `نورماليتي_سكريبتس_ابوجيدا` | `normality.scripts.ABUGIDA` | ثابت |
| `نورماليتي_سكريبتس_ارابيك` | `normality.scripts.ARABIC` | ثابت |
| `نورماليتي_سكريبتس_الفابيت` | `normality.scripts.ALPHABET` | ثابت |
| `نورماليتي_سكريبتس_سيريليك` | `normality.scripts.CYRILLIC` | ثابت |
| `نورماليتي_سكريبتس_سيلاباري` | `normality.scripts.SYLLABARY` | ثابت |
| `نورماليتي_سكريبتس_هانجول` | `normality.scripts.HANGUL` | ثابت |
| `نورماليتي_سكريبتس_هيستوريك` | `normality.scripts.HISTORIC` | ثابت |
| `نورماليتي_سكريبتس_ونكنون` | `normality.scripts.UNKNOWN` | ثابت |
| `نورماليتي_كلينينج_WS` | `normality.cleaning.WS` | ثابت |
| `نورماليتي_كونستانتس_WS` | `normality.constants.WS` | ثابت |
| `نورماليتي_ينكودينج_TYPE_تشيكينج` | `normality.encoding.TYPE_CHECKING` | ثابت |
| `نورماليتي_ينكودينج_افتراضي_ينكودينج` | `normality.encoding.DEFAULT_ENCODING` | ثابت |
