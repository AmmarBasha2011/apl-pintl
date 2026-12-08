"""مولّد تلقائياً — مكتبة pintl لـ APL.

مكتبة pintl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pintl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINTL_FUNCS = {
    "بينتل_بينتل_P_ينتل": "pintl.pintl.PIntl",
    "بينتل_بينتل_P_ينتل_جلب_نص": "pintl.pintl.PIntl.get_string",
    "بينتل_بينتل_P_ينتل_حمّل": "pintl.pintl.PIntl.load",
    "بينتل_بينتل_P_ينتل_ضبط_لغة": "pintl.pintl.PIntl.set_locale",
    "بينتل_بينتل_P_ينتل_فيل_ين_بارامس": "pintl.pintl.PIntl.fill_in_params",
    "بينتل_بينتل_ضبط_لغة": "pintl.pintl.set_locale",
}

PINTL_CONSTS = {
}

IMPORT_MODULES = ['pintl', 'pintl.pintl']
IMPORT_CHECK = r"(?<![\w.])(?:pintl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINTL_HELP = [
    "# pintl - مكتبة pintl للغة APL",
]

_PINTL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pintl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINTL_CONSTS:
        return PINTL_CONSTS[word]
    if word in PINTL_FUNCS:
        return PINTL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINTL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINTL_TOKEN.sub(_pintl_replace, text)
