"""مولّد تلقائياً — مكتبة oauth_cli_kit لـ APL.

مكتبة oauth_cli_kit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oauth_cli_kit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OAUTH_CLI_KIT_FUNCS = {
    "وث_كلي_كيت_ستوراج_توكين_ستوراج": "oauth_cli_kit.storage.TokenStorage",
    "وث_كلي_كيت_ستوراج_توكين_ستوراج_جلب_توكين_مسار": "oauth_cli_kit.storage.TokenStorage.get_token_path",
    "وث_كلي_كيت_ستوراج_توكين_ستوراج_حمّل": "oauth_cli_kit.storage.TokenStorage.load",
    "وث_كلي_كيت_ستوراج_توكين_ستوراج_ساف": "oauth_cli_kit.storage.TokenStorage.save",
    "وث_كلي_كيت_ستوراج_ملف_توكين_ستوراج": "oauth_cli_kit.storage.FileTokenStorage",
    "وث_كلي_كيت_ستوراج_ملف_توكين_ستوراج_جلب_توكين_مسار": "oauth_cli_kit.storage.FileTokenStorage.get_token_path",
    "وث_كلي_كيت_ستوراج_ملف_توكين_ستوراج_حمّل": "oauth_cli_kit.storage.FileTokenStorage.load",
    "وث_كلي_كيت_ستوراج_ملف_توكين_ستوراج_ساف": "oauth_cli_kit.storage.FileTokenStorage.save",
    "وث_كلي_كيت_فلو_جلب_توكين": "oauth_cli_kit.flow.get_token",
    "وث_كلي_كيت_فلو_لوجين_وث_ينتيراكتيف": "oauth_cli_kit.flow.login_oauth_interactive",
    "وث_كلي_كيت_موديلس_O_اوث_بروفيدير_إعداد": "oauth_cli_kit.models.OAuthProviderConfig",
    "وث_كلي_كيت_موديلس_O_اوث_توكين": "oauth_cli_kit.models.OAuthToken",
}

OAUTH_CLI_KIT_CONSTS = {
    "وث_كلي_كيت_سيرفير_سوكسيس_HTML": "oauth_cli_kit.server.SUCCESS_HTML",
    "وث_كلي_كيت_كونستانتس_سوكسيس_HTML": "oauth_cli_kit.constants.SUCCESS_HTML",
}

IMPORT_MODULES = ['oauth_cli_kit', 'oauth_cli_kit.constants', 'oauth_cli_kit.flow', 'oauth_cli_kit.models', 'oauth_cli_kit.server', 'oauth_cli_kit.storage']
IMPORT_CHECK = r"(?<![\w.])(?:oauth_cli_kit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OAUTH_CLI_KIT_HELP = [
    "# oauth_cli_kit - مكتبة oauth_cli_kit للغة APL",
]

_OAUTH_CLI_KIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oauth_cli_kit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OAUTH_CLI_KIT_CONSTS:
        return OAUTH_CLI_KIT_CONSTS[word]
    if word in OAUTH_CLI_KIT_FUNCS:
        return OAUTH_CLI_KIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OAUTH_CLI_KIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OAUTH_CLI_KIT_TOKEN.sub(_oauth_cli_kit_replace, text)
