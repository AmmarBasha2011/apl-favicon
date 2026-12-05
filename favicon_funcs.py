"""مولّد تلقائياً — مكتبة favicon لـ APL.

مكتبة favicon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية favicon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAVICON_FUNCS = {
    "فافيكون_فافيكون_افتراضي": "favicon.favicon.default",
    "فافيكون_فافيكون_تاجس": "favicon.favicon.tags",
    "فافيكون_فافيكون_جلب": "favicon.favicon.get",
    "فافيكون_فافيكون_ديمينسيونس": "favicon.favicon.dimensions",
    "فافيكون_فافيكون_هل_ابسولوت": "favicon.favicon.is_absolute",
    "فافيكون_فافيكون_يكون": "favicon.favicon.Icon",
}

FAVICON_CONSTS = {
}

IMPORT_MODULES = ['favicon', 'favicon.favicon']
IMPORT_CHECK = r"(?<![\w.])(?:favicon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAVICON_HELP = [
    "# favicon - مكتبة favicon للغة APL",
]

_FAVICON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _favicon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAVICON_CONSTS:
        return FAVICON_CONSTS[word]
    if word in FAVICON_FUNCS:
        return FAVICON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAVICON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAVICON_TOKEN.sub(_favicon_replace, text)
