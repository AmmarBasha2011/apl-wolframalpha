"""مولّد تلقائياً — مكتبة wolframalpha لـ APL.

مكتبة wolframalpha للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wolframalpha، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WOLFRAMALPHA_FUNCS = {
    "ولفرامالفا_اسومبتيون": "wolframalpha.Assumption",
    "ولفرامالفا_بود": "wolframalpha.Pod",
    "ولفرامالفا_خطأ_هاندلير": "wolframalpha.ErrorHandler",
    "ولفرامالفا_دوكومينت": "wolframalpha.Document",
    "ولفرامالفا_دوكومينت_ماك": "wolframalpha.Document.make",
    "ولفرامالفا_سوبود": "wolframalpha.Subpod",
    "ولفرامالفا_كسمل_منطقي": "wolframalpha.xml_bool",
    "ولفرامالفا_كلينت": "wolframalpha.Client",
    "ولفرامالفا_كلينت_اكويري": "wolframalpha.Client.aquery",
    "ولفرامالفا_كلينت_فروم_ينف": "wolframalpha.Client.from_env",
    "ولفرامالفا_كلينت_كويري": "wolframalpha.Client.query",
    "ولفرامالفا_نتيجة": "wolframalpha.Result",
    "ولفرامالفا_وارنينج": "wolframalpha.Warning",
    "ولفرامالفا_يدينتيتي": "wolframalpha.identity",
    "ولفرامالفا_يماج": "wolframalpha.Image",
}

WOLFRAMALPHA_CONSTS = {
}

IMPORT_MODULES = ['wolframalpha']
IMPORT_CHECK = r"(?<![\w.])(?:wolframalpha)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WOLFRAMALPHA_HELP = [
    "# wolframalpha - مكتبة wolframalpha للغة APL",
]

_WOLFRAMALPHA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wolframalpha_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WOLFRAMALPHA_CONSTS:
        return WOLFRAMALPHA_CONSTS[word]
    if word in WOLFRAMALPHA_FUNCS:
        return WOLFRAMALPHA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WOLFRAMALPHA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WOLFRAMALPHA_TOKEN.sub(_wolframalpha_replace, text)
