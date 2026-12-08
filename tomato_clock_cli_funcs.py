"""مولّد تلقائياً — مكتبة tomato_clock_cli لـ APL.

مكتبة cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOMATO_CLOCK_CLI_FUNCS = {
    "كلي_توماتو_كلوك_CLI": "cli.TomatoClockCLI",
    "كلي_توماتو_كلوك_CLI_أضف_تاسك": "cli.TomatoClockCLI.add_task",
    "كلي_توماتو_كلوك_CLI_احذف_تاسك": "cli.TomatoClockCLI.remove_task",
    "كلي_توماتو_كلوك_CLI_بدء_تيمير": "cli.TomatoClockCLI.start_timer",
    "كلي_توماتو_كلوك_CLI_قائمة_تاسكس": "cli.TomatoClockCLI.list_tasks",
    "كلي_مين": "cli.main",
}

TOMATO_CLOCK_CLI_CONSTS = {
}

IMPORT_MODULES = ['cli']
IMPORT_CHECK = r"(?<![\w.])(?:cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOMATO_CLOCK_CLI_HELP = [
    "# tomato_clock_cli - مكتبة cli للغة APL",
]

_TOMATO_CLOCK_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tomato_clock_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOMATO_CLOCK_CLI_CONSTS:
        return TOMATO_CLOCK_CLI_CONSTS[word]
    if word in TOMATO_CLOCK_CLI_FUNCS:
        return TOMATO_CLOCK_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOMATO_CLOCK_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOMATO_CLOCK_CLI_TOKEN.sub(_tomato_clock_cli_replace, text)
