"""مولّد تلقائياً — مكتبة dash_extensions لـ APL.

مكتبة dash_extensions — مكتبة dash_extensions للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dash_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DASH_EXTENSIONS_FUNCS = {
    "داش_يكستينسيونس_باجيس_اسيجن_كونتينير": "dash_extensions.pages.assign_container",
    "داش_يكستينسيونس_باجيس_سيتوب_باج_كومبونينتس": "dash_extensions.pages.setup_page_components",
    "داش_يكستينسيونس_باجيس_ضبط_افتراضي_كونتينير": "dash_extensions.pages.set_default_container",
    "داش_يكستينسيونس_باجيس_ضبط_باج_كونتينير_ستيل_ديسبلي_كونتينتس": "dash_extensions.pages.set_page_container_style_display_contents",
    "داش_يكستينسيونس_جافاسكريبت_ارو_فونكتيون": "dash_extensions.javascript.arrow_function",
    "داش_يكستينسيونس_جافاسكريبت_اسيجن": "dash_extensions.javascript.assign",
    "داش_يكستينسيونس_جافاسكريبت_فاريابل": "dash_extensions.javascript.variable",
    "داش_يكستينسيونس_جافاسكريبت_ناميسباك": "dash_extensions.javascript.Namespace",
    "داش_يكستينسيونس_جافاسكريبت_ناميسباك_أضف": "dash_extensions.javascript.Namespace.add",
    "داش_يكستينسيونس_جافاسكريبت_ناميسباك_فرّغ": "dash_extensions.javascript.Namespace.dump",
    "داش_داتيكو_بيند_اسيتس_فولدير": "dash_extensions.dataiku.bind_assets_folder",
    "داش_يكستينسيونس_ستريمينج_س_خيارات": "dash_extensions.streaming.sse_options",
    "داش_يكستينسيونس_ستريمينج_س_ميساج": "dash_extensions.streaming.sse_message",
    "داش_يكستينسيونس_سنيبيتس_تريجيريد": "dash_extensions.snippets.Triggered",
    "داش_يكستينسيونس_سنيبيتس_جلب_تريجيريد": "dash_extensions.snippets.get_triggered",
    "داش_يكستينسيونس_سنيبيتس_جينيرات_هتمل_تابل": "dash_extensions.snippets.generate_html_table",
    "داش_يكستينسيونس_سنيبيتس_فيكس_باج_حمّل_انتشور_يسوي": "dash_extensions.snippets.fix_page_load_anchor_issue",
    "داش_يكستينسيونس_فاليدات_اسيرت_نو_عشوائي_يدس": "dash_extensions.validate.assert_no_random_ids",
    "داش_يكستينسيونس_يفينتس_أضف_يفينت_ليستينير": "dash_extensions.events.add_event_listener",
    "داش_يكستينسيونس_يفينتس_جلب_يفينت_تريجير": "dash_extensions.events.get_event_trigger",
    "داش_يكستينسيونس_يفينتس_جلب_يفينت_ديبيندينسي": "dash_extensions.events.get_event_dependency",
    "داش_يكستينسيونس_يفينتس_ديسباتش_يفينت": "dash_extensions.events.dispatch_event",
    "داش_يكستينسيونس_يفينتس_ريجيستير_يفينت": "dash_extensions.events.register_event",
    "داش_يكستينسيونس_يفينتس_ريسولف_يفينت_كومبونينتس": "dash_extensions.events.resolve_event_components",
    "داش_يكستينسيونس_يفينتس_سيمبل_يفينت": "dash_extensions.events.SimpleEvent",
    "داش_يكستينسيونس_يفينتس_هل_يفينت_تريجير": "dash_extensions.events.is_event_trigger",
    "داش_يكستينسيونس_يفينتس_يفينت_موديل": "dash_extensions.events.EventModel",
    "داش_يكستينسيونس_يفينتس_يفينت_موديل_أضف_ليستينير": "dash_extensions.events.EventModel.add_listener",
    "داش_يكستينسيونس_يفينتس_يفينت_موديل_جلب_ديبيندينسي": "dash_extensions.events.EventModel.get_dependency",
    "داش_يكستينسيونس_يفينتس_يفينت_موديل_ديسباتش": "dash_extensions.events.EventModel.dispatch",
    "داش_يكستينسيونس_يفينتس_يفينت_موديل_هل_تريجير": "dash_extensions.events.EventModel.is_trigger",
    "داش_يكستينسيونس_ينريتش_أساس_موديل_ترانسفورم": "dash_extensions.enrich.BaseModelTransform",
    "داش_يكستينسيونس_ينريتش_ابلي_بريفيكس": "dash_extensions.enrich.apply_prefix",
    "داش_يكستينسيونس_ينريتش_افتراضي_بريفيكس_يسكاب": "dash_extensions.enrich.default_prefix_escape",
    "داش_يكستينسيونس_ينريتش_بريفيكس_ريكورسيفيلي": "dash_extensions.enrich.prefix_recursively",
    "داش_يكستينسيونس_ينريتش_بريفيكس_كومبونينت": "dash_extensions.enrich.prefix_component",
    "داش_يكستينسيونس_ينريتش_بريفيكس_يد_ترانسفورم": "dash_extensions.enrich.PrefixIdTransform",
    "داش_يكستينسيونس_ينريتش_بريفيكس_يد_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.PrefixIdTransform.apply_serverside",
    "داش_يكستينسيونس_ينريتش_بريفيكس_يد_ترانسفورم_ابلي_كلينتسيد": "dash_extensions.enrich.PrefixIdTransform.apply_clientside",
    "داش_يكستينسيونس_ينريتش_بريفيكس_يد_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.PrefixIdTransform.transform_layout",
    "داش_يكستينسيونس_ينريتش_بلوتلي_جسونيفي": "dash_extensions.enrich.plotly_jsonify",
    "داش_يكستينسيونس_ينريتش_بلوكينج_رد_نداء_ترانسفورم": "dash_extensions.enrich.BlockingCallbackTransform",
    "داش_يكستينسيونس_ينريتش_بلوكينج_رد_نداء_ترانسفورم_ابلي": "dash_extensions.enrich.BlockingCallbackTransform.apply",
    "داش_يكستينسيونس_ينريتش_بلوكينج_رد_نداء_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.BlockingCallbackTransform.apply_serverside",
    "داش_يكستينسيونس_ينريتش_بلوكينج_رد_نداء_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.BlockingCallbackTransform.transform_layout",
    "داش_يكستينسيونس_ينريتش_بويلد_فهرس": "dash_extensions.enrich.build_index",
    "داش_ينريتش_بيند_لوجير": "dash_extensions.enrich.bind_logger",
    "داش_يكستينسيونس_ينريتش_بيند_لودينج": "dash_extensions.enrich.bind_loading",
    "داش_يكستينسيونس_ينريتش_تريجير": "dash_extensions.enrich.Trigger",
    "داش_يكستينسيونس_ينريتش_تريجير_ترانسفورم": "dash_extensions.enrich.TriggerTransform",
    "داش_يكستينسيونس_ينريتش_تريجير_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.TriggerTransform.apply_serverside",
    "داش_يكستينسيونس_ينريتش_تريجير_ترانسفورم_ابلي_كلينتسيد": "dash_extensions.enrich.TriggerTransform.apply_clientside",
    "داش_يكستينسيونس_ينريتش_تريجير_صفّي": "dash_extensions.enrich.trigger_filter",
    "داش_ينريتش_جلب_افتراضي_سجل_وريتيرس": "dash_extensions.enrich.get_default_log_writers",
    "داش_ينريتش_جلب_نوتيفيكاتيون_سجل_وريتيرس": "dash_extensions.enrich.get_notification_log_writers",
    "داش_يكستينسيونس_ينريتش_داتاكلاس_ترانسفورم": "dash_extensions.enrich.DataclassTransform",
    "داش_يكستينسيونس_ينريتش_داش": "dash_extensions.enrich.Dash",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي": "dash_extensions.enrich.DashProxy",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي_رد_نداء": "dash_extensions.enrich.DashProxy.callback",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي_ريجيستير_سيليري_تاسكس": "dash_extensions.enrich.DashProxy.register_celery_tasks",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي_ريجيستير_كالباكس": "dash_extensions.enrich.DashProxy.register_callbacks",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي_كلينتسيد_رد_نداء": "dash_extensions.enrich.DashProxy.clientside_callback",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي_لونج_رد_نداء": "dash_extensions.enrich.DashProxy.long_callback",
    "داش_يكستينسيونس_ينريتش_داش_بروكسي_هيجاك": "dash_extensions.enrich.DashProxy.hijack",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت": "dash_extensions.enrich.DashBlueprint",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت_امسح": "dash_extensions.enrich.DashBlueprint.clear",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت_رد_نداء": "dash_extensions.enrich.DashBlueprint.callback",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت_ريجيستير": "dash_extensions.enrich.DashBlueprint.register",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت_ريجيستير_كالباكس": "dash_extensions.enrich.DashBlueprint.register_callbacks",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت_كلينتسيد_رد_نداء": "dash_extensions.enrich.DashBlueprint.clientside_callback",
    "داش_يكستينسيونس_ينريتش_داش_بلويبرينت_يمبيد": "dash_extensions.enrich.DashBlueprint.embed",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم": "dash_extensions.enrich.DashTransform",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_ابلي": "dash_extensions.enrich.DashTransform.apply",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.DashTransform.apply_serverside",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_ابلي_كلينتسيد": "dash_extensions.enrich.DashTransform.apply_clientside",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.DashTransform.transform_layout",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_جلب_ديبيندينت_ترانسفورمس": "dash_extensions.enrich.DashTransform.get_dependent_transforms",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_رتّب_مفتاح": "dash_extensions.enrich.DashTransform.sort_key",
    "داش_يكستينسيونس_ينريتش_داش_ترانسفورم_لياوت": "dash_extensions.enrich.DashTransform.layout",
    "داش_ينريتش_داش_لوجير": "dash_extensions.enrich.DashLogger",
    "داش_ينريتش_داش_لوجير_امسح": "dash_extensions.enrich.DashLogger.clear",
    "داش_ينريتش_داش_لوجير_جلب_اوتبوت": "dash_extensions.enrich.DashLogger.get_output",
    "داش_ينريتش_داش_لوجير_خطأ": "dash_extensions.enrich.DashLogger.error",
    "داش_ينريتش_داش_لوجير_سجل": "dash_extensions.enrich.DashLogger.log",
    "داش_ينريتش_داش_لوجير_معلومات": "dash_extensions.enrich.DashLogger.info",
    "داش_ينريتش_داش_لوجير_وارنينج": "dash_extensions.enrich.DashLogger.warning",
    "داش_يكستينسيونس_ينريتش_دورة_بريكير_ترانسفورم": "dash_extensions.enrich.CycleBreakerTransform",
    "داش_يكستينسيونس_ينريتش_دورة_بريكير_ترانسفورم_ابلي": "dash_extensions.enrich.CycleBreakerTransform.apply",
    "داش_يكستينسيونس_ينريتش_دورة_بريكير_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.CycleBreakerTransform.transform_layout",
    "داش_يكستينسيونس_ينريتش_دورة_بريكير_ينبوت": "dash_extensions.enrich.CycleBreakerInput",
    "داش_يكستينسيونس_ينريتش_دومي_ديبيندينسي": "dash_extensions.enrich.DummyDependency",
    "داش_يكستينسيونس_ينريتش_ديبيندينسي_كوليكتيون": "dash_extensions.enrich.DependencyCollection",
    "داش_يكستينسيونس_ينريتش_ديبيندينسي_كوليكتيون_ألحق": "dash_extensions.enrich.DependencyCollection.append",
    "داش_يكستينسيونس_ينريتش_ديبيندينسي_كوليكتيون_جلب": "dash_extensions.enrich.DependencyCollection.get",
    "داش_يكستينسيونس_ينريتش_ديبيندينسي_كوليكتيون_ضبط": "dash_extensions.enrich.DependencyCollection.set",
    "داش_يكستينسيونس_ينريتش_ديبيندينسي_كوليكتيون_فهرس": "dash_extensions.enrich.DependencyCollection.index",
    "داش_يكستينسيونس_ينريتش_ديناميك_بريفيكس": "dash_extensions.enrich.dynamic_prefix",
    "داش_يكستينسيونس_ينريتش_رد_نداء": "dash_extensions.enrich.callback",
    "داش_يكستينسيونس_ينريتش_رد_نداء_بلويبرينت": "dash_extensions.enrich.CallbackBlueprint",
    "داش_يكستينسيونس_ينريتش_رد_نداء_بلويبرينت_ريجيستير": "dash_extensions.enrich.CallbackBlueprint.register",
    "داش_يكستينسيونس_ينريتش_ريجيستير": "dash_extensions.enrich.register",
    "داش_يكستينسيونس_ينريتش_ريديس_باكيند": "dash_extensions.enrich.RedisBackend",
    "داش_يكستينسيونس_ينريتش_ريديس_باكيند_جلب": "dash_extensions.enrich.RedisBackend.get",
    "داش_يكستينسيونس_ينريتش_ستاتيفول_داش_ترانسفورم": "dash_extensions.enrich.StatefulDashTransform",
    "داش_ينريتش_سجل_إعداد": "dash_extensions.enrich.LogConfig",
    "داش_ينريتش_سجل_ترانسفورم": "dash_extensions.enrich.LogTransform",
    "داش_ينريتش_سجل_ترانسفورم_ابلي": "dash_extensions.enrich.LogTransform.apply",
    "داش_ينريتش_سجل_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.LogTransform.apply_serverside",
    "داش_ينريتش_سجل_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.LogTransform.transform_layout",
    "داش_ينريتش_سجل_ترانسفورم_جلب_ديبيندينت_ترانسفورمس": "dash_extensions.enrich.LogTransform.get_dependent_transforms",
    "داش_يكستينسيونس_ينريتش_سكيب_ينبوت_سيجنال_أضف_اوتبوت_سيجنال": "dash_extensions.enrich.skip_input_signal_add_output_signal",
    "داش_ينريتش_سيتوب_ديف_سجل_إعداد": "dash_extensions.enrich.setup_div_log_config",
    "داش_ينريتش_سيتوب_نوتيفيكاتيونس_سجل_إعداد": "dash_extensions.enrich.setup_notifications_log_config",
    "داش_يكستينسيونس_ينريتش_سيرفيرسيد": "dash_extensions.enrich.Serverside",
    "داش_يكستينسيونس_ينريتش_سيرفيرسيد_اوتبوت_ترانسفورم": "dash_extensions.enrich.ServersideOutputTransform",
    "داش_يكستينسيونس_ينريتش_سيرفيرسيد_باكيند": "dash_extensions.enrich.ServersideBackend",
    "داش_يكستينسيونس_ينريتش_سيرفيرسيد_باكيند_جلب": "dash_extensions.enrich.ServersideBackend.get",
    "داش_يكستينسيونس_ينريتش_سيرفيرسيد_باكيند_ضبط": "dash_extensions.enrich.ServersideBackend.set",
    "داش_يكستينسيونس_ينريتش_سيرفيرسيد_باكيند_يملك": "dash_extensions.enrich.ServersideBackend.has",
    "داش_يكستينسيونس_ينريتش_سيرياليزاتيون_ترانسفورم": "dash_extensions.enrich.SerializationTransform",
    "داش_يكستينسيونس_ينريتش_سيرياليزاتيون_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.SerializationTransform.apply_serverside",
    "داش_يكستينسيونس_ينريتش_سيرياليزاتيون_ترانسفورم_رتّب_مفتاح": "dash_extensions.enrich.SerializationTransform.sort_key",
    "داش_يكستينسيونس_ينريتش_صفّي_ارجس": "dash_extensions.enrich.filter_args",
    "داش_يكستينسيونس_ينريتش_فاليدات_ستروكتور": "dash_extensions.enrich.validate_structure",
    "داش_يكستينسيونس_ينريتش_كلينتسيد_رد_نداء": "dash_extensions.enrich.clientside_callback",
    "داش_يكستينسيونس_ينريتش_كوليكت_ارجس": "dash_extensions.enrich.collect_args",
    "داش_يكستينسيونس_ينريتش_لودينج_ترانسفورم": "dash_extensions.enrich.LoadingTransform",
    "داش_يكستينسيونس_ينريتش_لودينج_ترانسفورم_ابلي": "dash_extensions.enrich.LoadingTransform.apply",
    "داش_يكستينسيونس_ينريتش_لودينج_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.LoadingTransform.apply_serverside",
    "داش_يكستينسيونس_ينريتش_لودينج_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.LoadingTransform.transform_layout",
    "داش_يكستينسيونس_ينريتش_ملف_سيستيم_باكيند": "dash_extensions.enrich.FileSystemBackend",
    "داش_يكستينسيونس_ينريتش_ملف_سيستيم_باكيند_جلب": "dash_extensions.enrich.FileSystemBackend.get",
    "داش_يكستينسيونس_ينريتش_مولتيبليكسير_ترانسفورم": "dash_extensions.enrich.MultiplexerTransform",
    "داش_يكستينسيونس_ينريتش_مولتيبليكسير_ترانسفورم_ابلي": "dash_extensions.enrich.MultiplexerTransform.apply",
    "داش_ينريتش_نو_اوتبوت_ترانسفورم": "dash_extensions.enrich.NoOutputTransform",
    "داش_ينريتش_نو_اوتبوت_ترانسفورم_ابلي_سيرفيرسيد": "dash_extensions.enrich.NoOutputTransform.apply_serverside",
    "داش_ينريتش_نو_اوتبوت_ترانسفورم_ابلي_كلينتسيد": "dash_extensions.enrich.NoOutputTransform.apply_clientside",
    "داش_ينريتش_نو_اوتبوت_ترانسفورم_ترانسفورم_لياوت": "dash_extensions.enrich.NoOutputTransform.transform_layout",
    "داش_ينريتش_نو_اوتبوت_ترانسفورم_رتّب_مفتاح": "dash_extensions.enrich.NoOutputTransform.sort_key",
    "داش_يكستينسيونس_ينريتش_ينريتشيد_اوتبوت": "dash_extensions.enrich.EnrichedOutput",
}

DASH_EXTENSIONS_CONSTS = {
    "داش_يكستينسيونس_ينريتش_ديبيندينسي_ألحق_بريفيكس": "dash_extensions.enrich.DEPENDENCY_APPEND_PREFIX",
}

IMPORT_MODULES = ['dash_extensions', 'dash_extensions.BeforeAfter', 'dash_extensions.CycleBreaker', 'dash_extensions.DeferScript', 'dash_extensions.EventListener', 'dash_extensions.EventSource', 'dash_extensions.Keyboard', 'dash_extensions.Loading', 'dash_extensions.Lottie', 'dash_extensions.Mermaid', 'dash_extensions.Purify', 'dash_extensions.SSE', 'dash_extensions.WebSocket', 'dash_extensions.dataiku', 'dash_extensions.enrich', 'dash_extensions.events', 'dash_extensions.javascript', 'dash_extensions.pages', 'dash_extensions.snippets', 'dash_extensions.streaming', 'dash_extensions.validate']
IMPORT_CHECK = r"(?<![\w.])(?:dash_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DASH_EXTENSIONS_HELP = [
    "# dash_extensions - مكتبة dash_extensions — مكتبة dash_extensions للغة APL للغة APL",
]

_DASH_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dash_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DASH_EXTENSIONS_CONSTS:
        return DASH_EXTENSIONS_CONSTS[word]
    if word in DASH_EXTENSIONS_FUNCS:
        return DASH_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DASH_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DASH_EXTENSIONS_TOKEN.sub(_dash_extensions_replace, text)
