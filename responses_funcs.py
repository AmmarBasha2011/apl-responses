"""مولّد تلقائياً — مكتبة responses لـ APL.

محاكاة طلبات HTTP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية responses، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RESPONSES_FUNCS = {
    "ريسبونسز_أساس_ريسبونس": "responses.BaseResponse",
    "ريسبونسز_أساس_ريسبونس_جلب_ريسبونس": "responses.BaseResponse.get_response",
    "ريسبونسز_أساس_ريسبونس_جلب_هيديرس": "responses.BaseResponse.get_headers",
    "ريسبونسز_أساس_ريسبونس_مطابقات": "responses.BaseResponse.matches",
    "ريسبونسز_استدعاء": "responses.Call",
    "ريسبونسز_استدعاء_قائمة": "responses.CallList",
    "ريسبونسز_استدعاء_قائمة_أضف": "responses.CallList.add",
    "ريسبونسز_استدعاء_قائمة_أضف_استدعاء": "responses.CallList.add_call",
    "ريسبونسز_استدعاء_قائمة_ريسيت": "responses.CallList.reset",
    "ريسبونسز_باسثراوغ_ريسبونس": "responses.PassthroughResponse",
    "ريسبونسز_جسون_بارامس_ماتشير": "responses.json_params_matcher",
    "ريسبونسز_جلب_ورابيد": "responses.get_wrapped",
    "ريسبونسز_خطأ_منطقي": "responses.FalseBool",
    "ريسبونسز_رد_نداء_ريسبونس": "responses.CallbackResponse",
    "ريسبونسز_رد_نداء_ريسبونس_جلب_ريسبونس": "responses.CallbackResponse.get_response",
    "ريسبونسز_ريجيستريس_أول_طابق_ريجيستري": "responses.registries.FirstMatchRegistry",
    "ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_أضف": "responses.registries.FirstMatchRegistry.add",
    "ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_احذف": "responses.registries.FirstMatchRegistry.remove",
    "ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_جد": "responses.registries.FirstMatchRegistry.find",
    "ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_ريبلاك": "responses.registries.FirstMatchRegistry.replace",
    "ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_ريسيت": "responses.registries.FirstMatchRegistry.reset",
    "ريسبونسز_ريجيستريس_ورديريد_ريجيستري": "responses.registries.OrderedRegistry",
    "ريسبونسز_ريجيستريس_ورديريد_ريجيستري_جد": "responses.registries.OrderedRegistry.find",
    "ريسبونسز_ريسبونس": "responses.Response",
    "ريسبونسز_ريسبونس_جلب_ريسبونس": "responses.Response.get_response",
    "ريسبونسز_ريكويستس_موك": "responses.RequestsMock",
    "ريسبونسز_ريكويستس_موك_أضف": "responses.RequestsMock.add",
    "ريسبونسز_ريكويستس_موك_أضف_باسثرو": "responses.RequestsMock.add_passthru",
    "ريسبونسز_ريكويستس_موك_أضف_رد_نداء": "responses.RequestsMock.add_callback",
    "ريسبونسز_ريكويستس_موك_إيقاف": "responses.RequestsMock.stop",
    "ريسبونسز_ريكويستس_موك_احذف": "responses.RequestsMock.delete",
    "ريسبونسز_ريكويستس_موك_احذف_2": "responses.RequestsMock.remove",
    "ريسبونسز_ريكويستس_موك_اسيرت_استدعاء_عدد": "responses.RequestsMock.assert_call_count",
    "ريسبونسز_ريكويستس_موك_باتش": "responses.RequestsMock.patch",
    "ريسبونسز_ريكويستس_موك_بدء": "responses.RequestsMock.start",
    "ريسبونسز_ريكويستس_موك_بوت": "responses.RequestsMock.put",
    "ريسبونسز_ريكويستس_موك_بوست": "responses.RequestsMock.post",
    "ريسبونسز_ريكويستس_موك_جلب": "responses.RequestsMock.get",
    "ريسبونسز_ريكويستس_موك_جلب_ريجيستري": "responses.RequestsMock.get_registry",
    "ريسبونسز_ريكويستس_موك_خيارات": "responses.RequestsMock.options",
    "ريسبونسز_ريكويستس_موك_رأس": "responses.RequestsMock.head",
    "ريسبونسز_ريكويستس_موك_ريبلاك": "responses.RequestsMock.replace",
    "ريسبونسز_ريكويستس_موك_ريجيستيريد": "responses.RequestsMock.registered",
    "ريسبونسز_ريكويستس_موك_ريسيت": "responses.RequestsMock.reset",
    "ريسبونسز_ريكويستس_موك_فعّل": "responses.RequestsMock.activate",
    "ريسبونسز_ريكويستس_موك_وبسيرت": "responses.RequestsMock.upsert",
    "ريسبونسز_ريكويستس_موك_ونباوند_عند_سيند": "responses.RequestsMock.unbound_on_send",
    "ريسبونسز_ماتشيرس_بودي_ماتشير": "responses.matchers.body_matcher",
    "ريسبونسز_ماتشيرس_جسون_بارامس_ماتشير": "responses.matchers.json_params_matcher",
    "ريسبونسز_ماتشيرس_ريكويست_كوارجس_ماتشير": "responses.matchers.request_kwargs_matcher",
    "ريسبونسز_ماتشيرس_فراجمينت_يدينتيفير_ماتشير": "responses.matchers.fragment_identifier_matcher",
    "ريسبونسز_ماتشيرس_كويري_بارام_ماتشير": "responses.matchers.query_param_matcher",
    "ريسبونسز_ماتشيرس_كويري_نص_ماتشير": "responses.matchers.query_string_matcher",
    "ريسبونسز_ماتشيرس_مولتيبارت_ماتشير": "responses.matchers.multipart_matcher",
    "ريسبونسز_ماتشيرس_هيدير_ماتشير": "responses.matchers.header_matcher",
    "ريسبونسز_ماتشيرس_ورلينكوديد_بارامس_ماتشير": "responses.matchers.urlencoded_params_matcher",
    "ريسبونسز_ورلينكوديد_بارامس_ماتشير": "responses.urlencoded_params_matcher",
}

RESPONSES_CONSTS = {
    "ريسبونسز_GET": "responses.GET",
    "ريسبونسز_HEAD": "responses.HEAD",
    "ريسبونسز_PATCH": "responses.PATCH",
    "ريسبونسز_POST": "responses.POST",
    "ريسبونسز_PUT": "responses.PUT",
    "ريسبونسز_TYPE_تشيكينج": "responses.TYPE_CHECKING",
    "ريسبونسز_احذف": "responses.DELETE",
    "ريسبونسز_خيارات": "responses.OPTIONS",
    "ريسبونسز_ريجيستريس_TYPE_تشيكينج": "responses.registries.TYPE_CHECKING",
    "ريسبونسز_ريكويستس_موك_GET": "responses.RequestsMock.GET",
    "ريسبونسز_ريكويستس_موك_HEAD": "responses.RequestsMock.HEAD",
    "ريسبونسز_ريكويستس_موك_PATCH": "responses.RequestsMock.PATCH",
    "ريسبونسز_ريكويستس_موك_POST": "responses.RequestsMock.POST",
    "ريسبونسز_ريكويستس_موك_PUT": "responses.RequestsMock.PUT",
    "ريسبونسز_ريكويستس_موك_احذف_3": "responses.RequestsMock.DELETE",
    "ريسبونسز_ريكويستس_موك_خيارات_2": "responses.RequestsMock.OPTIONS",
}

IMPORT_MODULES = ['responses', 'responses.matchers', 'responses.registries']
IMPORT_CHECK = r"(?<![\w.])(?:responses)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RESPONSES_HELP = [
    "# responses - محاكاة طلبات HTTP",
]

_RESPONSES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _responses_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RESPONSES_CONSTS:
        return RESPONSES_CONSTS[word]
    if word in RESPONSES_FUNCS:
        return RESPONSES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RESPONSES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RESPONSES_TOKEN.sub(_responses_replace, text)
