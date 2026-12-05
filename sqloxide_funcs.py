"""مولّد تلقائياً — مكتبة sqloxide لـ APL.

مكتبة sqloxide للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqloxide، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLOXIDE_FUNCS = {
    "سقلوكسيد_سقلوكسيد_بارس_سقل": "sqloxide.sqloxide.parse_sql",
    "سقلوكسيد_سقلوكسيد_ريستور_است": "sqloxide.sqloxide.restore_ast",
    "سقلوكسيد_سقلوكسيد_موتات_ريلاتيونس": "sqloxide.sqloxide.mutate_relations",
    "سقلوكسيد_سقلوكسيد_موتات_يكسبريسيونس": "sqloxide.sqloxide.mutate_expressions",
    "سقلوكسيد_سقلوكسيد_يكستراكت_ريلاتيونس": "sqloxide.sqloxide.extract_relations",
    "سقلوكسيد_سقلوكسيد_يكستراكت_يكسبريسيونس": "sqloxide.sqloxide.extract_expressions",
}

SQLOXIDE_CONSTS = {
}

IMPORT_MODULES = ['sqloxide', 'sqloxide.sqloxide']
IMPORT_CHECK = r"(?<![\w.])(?:sqloxide)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLOXIDE_HELP = [
    "# sqloxide - مكتبة sqloxide للغة APL",
]

_SQLOXIDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqloxide_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLOXIDE_CONSTS:
        return SQLOXIDE_CONSTS[word]
    if word in SQLOXIDE_FUNCS:
        return SQLOXIDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLOXIDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLOXIDE_TOKEN.sub(_sqloxide_replace, text)
