"""مولّد تلقائياً — مكتبة apeye لـ APL.

مكتبة apeye للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apeye، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APEYE_FUNCS = {
    "ابي_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "apeye.cache.Cache",
    "ابي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_امسح": "apeye.cache.Cache.clear",
    "ابي_ذاكرة_مؤقتة_ذاكرة_مؤقتة_حمّل_ذاكرة_مؤقتة": "apeye.cache.Cache.load_cache",
    "ابي_ريكويستس_ورل_تريلينج_ريكويستس_URL": "apeye.requests_url.TrailingRequestsURL",
    "ابي_ريكويستس_ورل_ريكويستس_URL": "apeye.requests_url.RequestsURL",
    "ابي_ريكويستس_ورل_ريكويستس_URL_احذف": "apeye.requests_url.RequestsURL.delete",
    "ابي_ريكويستس_ورل_ريكويستس_URL_باتش": "apeye.requests_url.RequestsURL.patch",
    "ابي_ريكويستس_ورل_ريكويستس_URL_بوت": "apeye.requests_url.RequestsURL.put",
    "ابي_ريكويستس_ورل_ريكويستس_URL_بوست": "apeye.requests_url.RequestsURL.post",
    "ابي_ريكويستس_ورل_ريكويستس_URL_جلب": "apeye.requests_url.RequestsURL.get",
    "ابي_ريكويستس_ورل_ريكويستس_URL_خيارات": "apeye.requests_url.RequestsURL.options",
    "ابي_ريكويستس_ورل_ريكويستس_URL_رأس": "apeye.requests_url.RequestsURL.head",
    "ابي_ريكويستس_ورل_ريكويستس_URL_ريسولف": "apeye.requests_url.RequestsURL.resolve",
    "ابي_سلومبير_ورل_سلومبير_URL": "apeye.slumber_url.SlumberURL",
    "ابي_سلومبير_ورل_سلومبير_URL_احذف": "apeye.slumber_url.SlumberURL.delete",
    "ابي_سلومبير_ورل_سلومبير_URL_باتش": "apeye.slumber_url.SlumberURL.patch",
    "ابي_سلومبير_ورل_سلومبير_URL_بوت": "apeye.slumber_url.SlumberURL.put",
    "ابي_سلومبير_ورل_سلومبير_URL_بوست": "apeye.slumber_url.SlumberURL.post",
    "ابي_سلومبير_ورل_سلومبير_URL_جلب": "apeye.slumber_url.SlumberURL.get",
    "ابي_سلومبير_ورل_سلومبير_URL_خيارات": "apeye.slumber_url.SlumberURL.options",
    "ابي_سلومبير_ورل_سلومبير_URL_رأس": "apeye.slumber_url.SlumberURL.head",
    "ابي_سلومبير_ورل_سلومبير_URL_ورل": "apeye.slumber_url.SlumberURL.url",
    "ابي_سلومبير_ورل_سيرياليزيرس_جسون_سيرياليزير": "apeye.slumber_url.serializers.JsonSerializer",
    "ابي_سلومبير_ورل_سيرياليزيرس_جسون_سيرياليزير_دومبس": "apeye.slumber_url.serializers.JsonSerializer.dumps",
    "ابي_سلومبير_ورل_سيرياليزيرس_جسون_سيرياليزير_لودس": "apeye.slumber_url.serializers.JsonSerializer.loads",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير": "apeye.slumber_url.serializers.Serializer",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_جلب_كونتينت_نوع": "apeye.slumber_url.serializers.Serializer.get_content_type",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_دومبس": "apeye.slumber_url.serializers.Serializer.dumps",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_ريجيستري": "apeye.slumber_url.serializers.SerializerRegistry",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_ريجيستري_جلب_سيرياليزير": "apeye.slumber_url.serializers.SerializerRegistry.get_serializer",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_ريجيستري_جلب_كونتينت_نوع": "apeye.slumber_url.serializers.SerializerRegistry.get_content_type",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_ريجيستري_دومبس": "apeye.slumber_url.serializers.SerializerRegistry.dumps",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_ريجيستري_لودس": "apeye.slumber_url.serializers.SerializerRegistry.loads",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_لودس": "apeye.slumber_url.serializers.Serializer.loads",
    "ابي_سلومبير_ورل_سيرياليزيرس_سيرياليزير_نوت_افيلابل": "apeye.slumber_url.serializers.SerializerNotAvailable",
    "ابي_سلومبير_ورل_يكسيبتيونس_سلومبير_أساس_استثناء": "apeye.slumber_url.exceptions.SlumberBaseException",
    "ابي_سلومبير_ورل_يكسيبتيونس_سلومبير_هتب_أساس_استثناء": "apeye.slumber_url.exceptions.SlumberHttpBaseException",
    "ابي_سلومبير_ورل_يكسيبتيونس_هتب_سيرفير_خطأ": "apeye.slumber_url.exceptions.HttpServerError",
    "ابي_سلومبير_ورل_يكسيبتيونس_هتب_كلينت_خطأ": "apeye.slumber_url.exceptions.HttpClientError",
    "ابي_سلومبير_ورل_يكسيبتيونس_هتب_نوت_فاوند_خطأ": "apeye.slumber_url.exceptions.HttpNotFoundError",
    "ابي_معدل_ليميتير_HTTP_ذاكرة_مؤقتة": "apeye.rate_limiter.HTTPCache",
    "ابي_معدل_ليميتير_HTTP_ذاكرة_مؤقتة_امسح": "apeye.rate_limiter.HTTPCache.clear",
    "ابي_معدل_ليميتير_معدل_حد": "apeye.rate_limiter.rate_limit",
    "ابي_معدل_ليميتير_معدل_حد_ادابتير": "apeye.rate_limiter.RateLimitAdapter",
    "ابي_معدل_ليميتير_معدل_حد_ادابتير_سيند": "apeye.rate_limiter.RateLimitAdapter.send",
    "ابي_معدل_ليميتير_معدل_حد_ادابتير_معدل_ليميتيد_سيند": "apeye.rate_limiter.RateLimitAdapter.rate_limited_send",
    "ابي_ورل_URL": "apeye.url.URL",
    "ابي_ورل_URL_جوينورل": "apeye.url.URL.joinurl",
    "ابي_ورل_URL_ريلاتيف_إلى": "apeye.url.URL.relative_to",
    "ابي_ورل_URL_صارم_كومبار": "apeye.url.URL.strict_compare",
    "ابي_ورل_URL_فروم_أجزاء": "apeye.url.URL.from_parts",
    "ابي_ورل_URL_مسار": "apeye.url.URLPath",
    "ابي_ورل_URL_مسار_اس_وري": "apeye.url.URLPath.as_uri",
    "ابي_ورل_URL_مسار_جوينباث": "apeye.url.URLPath.joinpath",
    "ابي_ورل_URL_مسار_ريلاتيف_إلى": "apeye.url.URLPath.relative_to",
    "ابي_ورل_URL_مسار_هل_ابسولوت": "apeye.url.URLPath.is_absolute",
    "ابي_ورل_URL_ويث_اسم": "apeye.url.URL.with_name",
    "ابي_ورل_URL_ويث_سوفيكس": "apeye.url.URL.with_suffix",
    "ابي_ورل_دومين": "apeye.url.Domain",
    "ابي_يميل_فاليداتور_فاليداتيد_يميل": "apeye.email_validator.ValidatedEmail",
    "ابي_يميل_فاليداتور_فاليداتيد_يميل_اس_قاموس": "apeye.email_validator.ValidatedEmail.as_dict",
}

APEYE_CONSTS = {
    "ابي_ورل_TYPE_تشيكينج": "apeye.url.TYPE_CHECKING",
}

IMPORT_MODULES = ['apeye', 'apeye.cache', 'apeye.email_validator', 'apeye.rate_limiter', 'apeye.requests_url', 'apeye.slumber_url', 'apeye.slumber_url.exceptions', 'apeye.slumber_url.serializers', 'apeye.url']
IMPORT_CHECK = r"(?<![\w.])(?:apeye)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APEYE_HELP = [
    "# apeye - مكتبة apeye للغة APL",
]

_APEYE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apeye_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APEYE_CONSTS:
        return APEYE_CONSTS[word]
    if word in APEYE_FUNCS:
        return APEYE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APEYE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APEYE_TOKEN.sub(_apeye_replace, text)
