"""مولّد تلقائياً — مكتبة tika_client لـ APL.

مكتبة tika_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tika_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIKA_CLIENT_FUNCS = {
    "تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس": "tika_client.data_models.TikaResponse",
    "تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_بارس_تاريخ_ووقت_نص": "tika_client.data_models.TikaResponse.parse_datetime_string",
    "تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_ريس_فور_بارس_ستاتوس": "tika_client.data_models.TikaResponse.raise_for_parse_status",
    "تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_قائمة": "tika_client.data_models.TikaResponseList",
    "تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_قائمة_ريس_فور_بارس_ستاتوس": "tika_client.data_models.TikaResponseList.raise_for_parse_status",
    "تيكا_كلينت_بيانات_موديلس_تيكا_مفتاح": "tika_client.data_models.TikaKey",
    "تيكا_كلينت_بيانات_موديلس_دوبلين_كور_مفتاح": "tika_client.data_models.DublinCoreKey",
    "تيكا_كلينت_بيانات_موديلس_كسمب_مفتاح": "tika_client.data_models.XmpKey",
    "تيكا_كلينت_بيانات_موديلس_وثير_تيكا_مفاتيح": "tika_client.data_models.OtherTikaKeys",
    "تيكا_كلينت_كلينت_أساس_تيكا_كلينت": "tika_client.client.BaseTikaClient",
    "تيكا_كلينت_كلينت_اسينك_تيكا_كلينت": "tika_client.client.AsyncTikaClient",
    "تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_تيكا": "tika_client.client.AsyncTikaClient.tika",
    "تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_رميتا": "tika_client.client.AsyncTikaClient.rmeta",
    "تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_كلينت": "tika_client.client.AsyncTikaClient.client",
    "تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_ميتاداتا": "tika_client.client.AsyncTikaClient.metadata",
    "تيكا_كلينت_كلينت_تيكا_كلينت": "tika_client.client.TikaClient",
    "تيكا_كلينت_كلينت_تيكا_كلينت_تيكا": "tika_client.client.TikaClient.tika",
    "تيكا_كلينت_كلينت_تيكا_كلينت_رميتا": "tika_client.client.TikaClient.rmeta",
    "تيكا_كلينت_كلينت_تيكا_كلينت_كلينت": "tika_client.client.TikaClient.client",
    "تيكا_كلينت_كلينت_تيكا_كلينت_ميتاداتا": "tika_client.client.TikaClient.metadata",
    "تيكا_كلينت_يكسيبتيونس_تيكا_باد_ريكويست_خطأ": "tika_client.exceptions.TikaBadRequestError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_بارتيال_بارس_خطأ": "tika_client.exceptions.TikaPartialParseError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_بارس_خطأ": "tika_client.exceptions.TikaParseError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_بارس_خطأ_جمّع": "tika_client.exceptions.TikaParseErrorGroup",
    "تيكا_كلينت_يكسيبتيونس_تيكا_بارس_خطأ_جمّع_ديريف": "tika_client.exceptions.TikaParseErrorGroup.derive",
    "تيكا_كلينت_يكسيبتيونس_تيكا_بيلود_تو_لارج_خطأ": "tika_client.exceptions.TikaPayloadTooLargeError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_خطأ": "tika_client.exceptions.TikaError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_ساتوراتيد_خطأ": "tika_client.exceptions.TikaSaturatedError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_سيرفير_خطأ": "tika_client.exceptions.TikaServerError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_كراش_خطأ": "tika_client.exceptions.TikaCrashError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_كونتينير_بارس_خطأ": "tika_client.exceptions.TikaContainerParseError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_مهلة_خطأ": "tika_client.exceptions.TikaTimeoutError",
    "تيكا_كلينت_يكسيبتيونس_تيكا_يمبيديد_بارس_خطأ": "tika_client.exceptions.TikaEmbeddedParseError",
    "تيكا_كلينت_يكسيبتيونس_ريس_فور_تيكا_ستاتوس": "tika_client.exceptions.raise_for_tika_status",
    "تيكا_كلينت_يكسيبتيونس_هتب_ستاتوس_خطأ": "tika_client.exceptions.HttpStatusError",
}

TIKA_CLIENT_CONSTS = {
    "تيكا_كلينت_كلينت_TYPE_تشيكينج": "tika_client.client.TYPE_CHECKING",
    "تيكا_كلينت_يكسيبتيونس_TYPE_تشيكينج": "tika_client.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['tika_client', 'tika_client.client', 'tika_client.data_models', 'tika_client.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:tika_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIKA_CLIENT_HELP = [
    "# tika_client - مكتبة tika_client للغة APL",
]

_TIKA_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tika_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIKA_CLIENT_CONSTS:
        return TIKA_CLIENT_CONSTS[word]
    if word in TIKA_CLIENT_FUNCS:
        return TIKA_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIKA_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIKA_CLIENT_TOKEN.sub(_tika_client_replace, text)
