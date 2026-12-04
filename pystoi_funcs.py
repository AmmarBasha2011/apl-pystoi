"""مولّد تلقائياً — مكتبة pystoi لـ APL.

مكتبة pystoi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pystoi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSTOI_FUNCS = {
    "بيستوي_وتيلس_احذف_سيلينت_فراميس": "pystoi.utils.remove_silent_frames",
    "بيستوي_وتيلس_رو_كول_نورماليز": "pystoi.utils.row_col_normalize",
    "بيستوي_وتيلس_ريسامبل_وكت": "pystoi.utils.resample_oct",
    "بيستوي_وتيلس_ستفت": "pystoi.utils.stft",
    "بيستوي_وتيلس_فيكت_تو_نورم": "pystoi.utils.vect_two_norm",
}

PYSTOI_CONSTS = {
    "بيستوي_وتيلس_EPS": "pystoi.utils.EPS",
}

IMPORT_MODULES = ['pystoi', 'pystoi.stoi', 'pystoi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pystoi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSTOI_HELP = [
    "# pystoi - مكتبة pystoi للغة APL",
]

_PYSTOI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pystoi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSTOI_CONSTS:
        return PYSTOI_CONSTS[word]
    if word in PYSTOI_FUNCS:
        return PYSTOI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSTOI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSTOI_TOKEN.sub(_pystoi_replace, text)
