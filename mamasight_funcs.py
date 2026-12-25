"""مولّد تلقائياً — مكتبة mamasight لـ APL.

مكتبة mamasight للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mamasight، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAMASIGHT_FUNCS = {
    "مكتبة_سكرين_بارسير_سكرين_بارسير": "mamasight.screen_parser.ScreenParser",
    "مكتبة_سكرين_بارسير_سكرين_بارسير_اناليز": "mamasight.screen_parser.ScreenParser.analyze",
    "مكتبة_سكرين_بارسير_سكرين_بارسير_ساف_انوتاتيد_يماج": "mamasight.screen_parser.ScreenParser.save_annotated_image",
    "مكتبة_سكرين_بارسير_سكرين_بارسير_سيتوب": "mamasight.screen_parser.ScreenParser.setup",
    "مكتبة_وتيلس_تري_هوجينجفاك_دونلود": "mamasight.utils.try_huggingface_download",
    "مكتبة_وتيلس_تشيك_ديفيك_افيلابيليتي": "mamasight.utils.check_device_availability",
    "مكتبة_وتيلس_دونلود_موديل": "mamasight.utils.download_model",
}

MAMASIGHT_CONSTS = {
}

IMPORT_MODULES = ['mamasight', 'mamasight.screen_parser', 'mamasight.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mamasight)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAMASIGHT_HELP = [
    "# mamasight - مكتبة mamasight للغة APL",
]

_MAMASIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mamasight_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAMASIGHT_CONSTS:
        return MAMASIGHT_CONSTS[word]
    if word in MAMASIGHT_FUNCS:
        return MAMASIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAMASIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAMASIGHT_TOKEN.sub(_mamasight_replace, text)
