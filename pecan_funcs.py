"""مولّد تلقائياً — مكتبة pecan لـ APL.

مكتبة pecan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pecan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PECAN_FUNCS = {
    "بيكان_تيمبلاتينج_جسون_رينديرير": "pecan.templating.JsonRenderer",
    "بيكان_تيمبلاتينج_جسون_رينديرير_ريندير": "pecan.templating.JsonRenderer.render",
    "بيكان_تيمبلاتينج_جينجا_رينديرير": "pecan.templating.JinjaRenderer",
    "بيكان_تيمبلاتينج_جينجا_رينديرير_ريندير": "pecan.templating.JinjaRenderer.render",
    "بيكان_تيمبلاتينج_رينديرير_فاكتوري": "pecan.templating.RendererFactory",
    "بيكان_تيمبلاتينج_رينديرير_فاكتوري_أضف_رينديريرس": "pecan.templating.RendererFactory.add_renderers",
    "بيكان_تيمبلاتينج_رينديرير_فاكتوري_افيلابل": "pecan.templating.RendererFactory.available",
    "بيكان_تيمبلاتينج_رينديرير_فاكتوري_جلب": "pecan.templating.RendererFactory.get",
    "بيكان_تيمبلاتينج_رينديرير_فاكتوري_مفاتيح": "pecan.templating.RendererFactory.keys",
    "بيكان_تيمبلاتينج_فورمات_جينجا_خطأ": "pecan.templating.format_jinja_error",
    "بيكان_تيمبلاتينج_فورمات_سطر_كونتيكست": "pecan.templating.format_line_context",
    "بيكان_تيمبلاتينج_فورمات_ماكو_خطأ": "pecan.templating.format_mako_error",
    "بيكان_تيمبلاتينج_ماكو_رينديرير": "pecan.templating.MakoRenderer",
    "بيكان_تيمبلاتينج_ماكو_رينديرير_ريندير": "pecan.templating.MakoRenderer.render",
    "بيكان_تيمبلاتينج_يكسترا_ناميسباك": "pecan.templating.ExtraNamespace",
    "بيكان_تيمبلاتينج_يكسترا_ناميسباك_حدّث": "pecan.templating.ExtraNamespace.update",
    "بيكان_تيمبلاتينج_يكسترا_ناميسباك_ماك_نس": "pecan.templating.ExtraNamespace.make_ns",
    "بيكان_جسونيفي_جسونيفي": "pecan.jsonify.jsonify",
    "بيكان_جسونيفي_جينيريك_JSON": "pecan.jsonify.GenericJSON",
    "بيكان_جسونيفي_جينيريك_JSON_افتراضي": "pecan.jsonify.GenericJSON.default",
    "بيكان_جسونيفي_جينيريك_فونكتيون_JSON": "pecan.jsonify.GenericFunctionJSON",
    "بيكان_جسونيفي_جينيريك_فونكتيون_JSON_افتراضي": "pecan.jsonify.GenericFunctionJSON.default",
    "بيكان_جسونيفي_ليجاسي_رو": "pecan.jsonify.LegacyRow",
    "بيكان_جسونيفي_ليجاسي_كورسور_نتيجة": "pecan.jsonify.LegacyCursorResult",
    "بيكان_جسونيفي_هل_ساوبجيكت": "pecan.jsonify.is_saobject",
    "بيكان_جسونيفي_ويث_وهين_نوع": "pecan.jsonify.with_when_type",
    "بيكان_جسونيفي_ينكود": "pecan.jsonify.encode",
    "بيكان_ديبلوي_ديبلوي": "pecan.deploy.deploy",
    "بيكان_ديكوراتورس_اكسيبت_نونكانونيكال": "pecan.decorators.accept_noncanonical",
    "بيكان_ديكوراتورس_بعد_اكتيون": "pecan.decorators.after_action",
    "بيكان_ديكوراتورس_بعد_رولباك": "pecan.decorators.after_rollback",
    "بيكان_ديكوراتورس_بعد_كوميت": "pecan.decorators.after_commit",
    "بيكان_ديكوراتورس_ترانساكتيونال": "pecan.decorators.transactional",
    "بيكان_ديكوراتورس_وهين_فور": "pecan.decorators.when_for",
    "بيكان_ديكوراتورس_يكسبوس": "pecan.decorators.expose",
    "بيكان_راوتينج_بيكان_نوت_فاوند": "pecan.routing.PecanNotFound",
    "بيكان_راوتينج_جد_وبجيكت": "pecan.routing.find_object",
    "بيكان_راوتينج_راوت": "pecan.routing.route",
    "بيكان_راوتينج_لوكوب_كونترولير": "pecan.routing.lookup_controller",
    "بيكان_راوتينج_نون_كانونيكال_مسار": "pecan.routing.NonCanonicalPath",
    "بيكان_راوتينج_هاندل_لوكوب_ترافيرسال": "pecan.routing.handle_lookup_traversal",
    "بيكان_ريست_ريست_كونترولير": "pecan.rest.RestController",
    "بيكان_سجل_كولور_فورماتير": "pecan.log.ColorFormatter",
    "بيكان_سجل_كولور_فورماتير_فورمات": "pecan.log.ColorFormatter.format",
    "بيكان_سكافولدس_أساس_سكافولد": "pecan.scaffolds.BaseScaffold",
    "بيكان_سكافولدس_انسخ_دير": "pecan.scaffolds.copy_dir",
    "بيكان_سكافولدس_بيكان_سكافولد": "pecan.scaffolds.PecanScaffold",
    "بيكان_سكافولدس_بيكان_سكافولد_انسخ_إلى": "pecan.scaffolds.PecanScaffold.copy_to",
    "بيكان_سكافولدس_بيكان_سكافولد_نورماليز_اوتبوت_دير": "pecan.scaffolds.PecanScaffold.normalize_output_dir",
    "بيكان_سكافولدس_بيكان_سكافولد_نورماليز_بكج_اسم": "pecan.scaffolds.PecanScaffold.normalize_pkg_name",
    "بيكان_سكافولدس_ريست_API_سكافولد": "pecan.scaffolds.RestAPIScaffold",
    "بيكان_سكافولدس_ريندير_تيمبلات": "pecan.scaffolds.render_template",
    "بيكان_سكافولدس_سوبستيتوت_فيلينام": "pecan.scaffolds.substitute_filename",
    "بيكان_سكافولدس_ماكيديرس": "pecan.scaffolds.makedirs",
    "بيكان_سيكور_سيكور": "pecan.secure.secure",
    "بيكان_سيكور_سيكور_كونترولير": "pecan.secure.SecureController",
    "بيكان_سيكور_سيكور_كونترولير_أساس": "pecan.secure.SecureControllerBase",
    "بيكان_سيكور_سيكور_كونترولير_أساس_تشيك_بيرميسيونس": "pecan.secure.SecureControllerBase.check_permissions",
    "بيكان_سيكور_سيكور_كونترولير_ميتا": "pecan.secure.SecureControllerMeta",
    "بيكان_سيكور_كروس_باونداري": "pecan.secure.cross_boundary",
    "بيكان_سيكور_هاندل_سيكوريتي": "pecan.secure.handle_security",
    "بيكان_سيكور_ونلوكيد": "pecan.secure.unlocked",
    "بيكان_كور_ابورت": "pecan.core.abort",
    "بيكان_كور_بروكسي": "pecan.core.proxy",
    "بيكان_كور_بيكان": "pecan.core.Pecan",
    "بيكان_كور_بيكان_أساس": "pecan.core.PecanBase",
    "بيكان_كور_بيكان_أساس_جد_كونترولير": "pecan.core.PecanBase.find_controller",
    "بيكان_كور_بيكان_أساس_جلب_ارجس": "pecan.core.PecanBase.get_args",
    "بيكان_كور_بيكان_أساس_ديتيرمين_هوكس": "pecan.core.PecanBase.determine_hooks",
    "بيكان_كور_بيكان_أساس_راوت": "pecan.core.PecanBase.route",
    "بيكان_كور_بيكان_أساس_ريندير": "pecan.core.PecanBase.render",
    "بيكان_كور_بيكان_أساس_هاندل_هوكس": "pecan.core.PecanBase.handle_hooks",
    "بيكان_كور_بيكان_أساس_ينفوك_كونترولير": "pecan.core.PecanBase.invoke_controller",
    "بيكان_كور_بيكان_جد_كونترولير": "pecan.core.Pecan.find_controller",
    "بيكان_كور_بيكان_هاندل_هوكس": "pecan.core.Pecan.handle_hooks",
    "بيكان_كور_بيكان_ينيت_كونتيكست_لوكال": "pecan.core.Pecan.init_context_local",
    "بيكان_كور_حمّل_اب": "pecan.core.load_app",
    "بيكان_كور_راوتينج_حالة": "pecan.core.RoutingState",
    "بيكان_كور_ريديريكت": "pecan.core.redirect",
    "بيكان_كور_ريسبونس": "pecan.core.Response",
    "بيكان_كور_ريكويست": "pecan.core.Request",
    "بيكان_كور_ريندير": "pecan.core.render",
    "بيكان_كور_وفيريد_تيمبلات": "pecan.core.override_template",
    "بيكان_كور_يكسبليسيت_بيكان": "pecan.core.ExplicitPecan",
    "بيكان_كور_يكسبليسيت_بيكان_جلب_ارجس": "pecan.core.ExplicitPecan.get_args",
    "بيكان_كوماندس_أساس_أساس_كوماند": "pecan.commands.base.BaseCommand",
    "بيكان_كوماندس_أساس_أساس_كوماند_بارينت": "pecan.commands.base.BaseCommandParent",
    "بيكان_كوماندس_أساس_أساس_كوماند_بارينت_حمّل_اب": "pecan.commands.base.BaseCommandParent.load_app",
    "بيكان_كوماندس_أساس_أساس_كوماند_بارينت_شغّل": "pecan.commands.base.BaseCommandParent.run",
    "بيكان_كوماندس_أساس_أساس_كوماند_ميتا": "pecan.commands.base.BaseCommandMeta",
    "بيكان_كوماندس_أساس_كوماند_رونير": "pecan.commands.base.CommandRunner",
    "بيكان_كوماندس_أساس_كوماند_رونير_بارس_سوب_كوماندس": "pecan.commands.base.CommandRunner.parse_sub_commands",
    "بيكان_كوماندس_أساس_كوماند_رونير_شغّل": "pecan.commands.base.CommandRunner.run",
    "بيكان_كوماندس_أساس_كوماند_رونير_هاندل_كوماند_سطر": "pecan.commands.base.CommandRunner.handle_command_line",
    "بيكان_كوماندس_أساس_كوماند_ماناجير": "pecan.commands.base.CommandManager",
    "بيكان_كوماندس_أساس_كوماند_ماناجير_أضف": "pecan.commands.base.CommandManager.add",
    "بيكان_كوماندس_أساس_كوماند_ماناجير_حمّل_كوماندس": "pecan.commands.base.CommandManager.load_commands",
    "بيكان_كوماندس_أساس_هيلبفول_ارجومينت_بارسير": "pecan.commands.base.HelpfulArgumentParser",
    "بيكان_كوماندس_أساس_هيلبفول_ارجومينت_بارسير_خطأ": "pecan.commands.base.HelpfulArgumentParser.error",
    "بيكان_كوماندس_إنشاء_إنشاء_كوماند": "pecan.commands.create.CreateCommand",
    "بيكان_كوماندس_إنشاء_إنشاء_كوماند_شغّل": "pecan.commands.create.CreateCommand.run",
    "بيكان_كوماندس_إنشاء_سكافولد_ماناجير": "pecan.commands.create.ScaffoldManager",
    "بيكان_كوماندس_إنشاء_سكافولد_ماناجير_أضف": "pecan.commands.create.ScaffoldManager.add",
    "بيكان_كوماندس_إنشاء_سكافولد_ماناجير_حمّل_سكافولدس": "pecan.commands.create.ScaffoldManager.load_scaffolds",
    "بيكان_كوماندس_سيرف_بيكان_WSGI_ريكويست_هاندلير": "pecan.commands.serve.PecanWSGIRequestHandler",
    "بيكان_كوماندس_سيرف_بيكان_WSGI_ريكويست_هاندلير_سجل_ميساج": "pecan.commands.serve.PecanWSGIRequestHandler.log_message",
    "بيكان_كوماندس_سيرف_جونيكورن_شغّل": "pecan.commands.serve.gunicorn_run",
    "بيكان_كوماندس_سيرف_سيرف_كوماند": "pecan.commands.serve.ServeCommand",
    "بيكان_كوماندس_سيرف_سيرف_كوماند_إنشاء_سوبروسيس": "pecan.commands.serve.ServeCommand.create_subprocess",
    "بيكان_كوماندس_سيرف_سيرف_كوماند_باثس_إلى_مونيتور": "pecan.commands.serve.ServeCommand.paths_to_monitor",
    "بيكان_كوماندس_سيرف_سيرف_كوماند_سيرف": "pecan.commands.serve.ServeCommand.serve",
    "بيكان_كوماندس_سيرف_سيرف_كوماند_شغّل": "pecan.commands.serve.ServeCommand.run",
    "بيكان_كوماندس_سيرف_سيرف_كوماند_واتش_اند_سباون": "pecan.commands.serve.ServeCommand.watch_and_spawn",
    "بيكان_كوماندس_شيل_B_بيثون_شيل": "pecan.commands.shell.BPythonShell",
    "بيكان_كوماندس_شيل_B_بيثون_شيل_ينفوك": "pecan.commands.shell.BPythonShell.invoke",
    "بيكان_كوماندس_شيل_I_بيثون_شيل": "pecan.commands.shell.IPythonShell",
    "بيكان_كوماندس_شيل_I_بيثون_شيل_ينفوك": "pecan.commands.shell.IPythonShell.invoke",
    "بيكان_كوماندس_شيل_شيل_كوماند": "pecan.commands.shell.ShellCommand",
    "بيكان_كوماندس_شيل_شيل_كوماند_حمّل_موديل": "pecan.commands.shell.ShellCommand.load_model",
    "بيكان_كوماندس_شيل_شيل_كوماند_شغّل": "pecan.commands.shell.ShellCommand.run",
    "بيكان_كوماندس_شيل_شيل_كوماند_ينفوك_شيل": "pecan.commands.shell.ShellCommand.invoke_shell",
    "بيكان_كوماندس_شيل_ناتيف_بيثون_شيل": "pecan.commands.shell.NativePythonShell",
    "بيكان_كوماندس_شيل_ناتيف_بيثون_شيل_ينفوك": "pecan.commands.shell.NativePythonShell.invoke",
    "بيكان_كومبات_جيتارجسبيك": "pecan.compat.getargspec",
    "بيكان_كومبات_هل_باوند_ميثود": "pecan.compat.is_bound_method",
    "بيكان_كونفيجوراتيون_إعداد": "pecan.configuration.Config",
    "بيكان_كونفيجوراتيون_إعداد_إلى_قاموس": "pecan.configuration.Config.to_dict",
    "بيكان_كونفيجوراتيون_إعداد_جلب": "pecan.configuration.Config.get",
    "بيكان_كونفيجوراتيون_إعداد_حدّث": "pecan.configuration.Config.update",
    "بيكان_كونفيجوراتيون_إعداد_قاموس": "pecan.configuration.ConfigDict",
    "بيكان_كونفيجوراتيون_إعداد_يمبتي": "pecan.configuration.Config.empty",
    "بيكان_كونفيجوراتيون_جلب_كونف_مسار_فروم_ينف": "pecan.configuration.get_conf_path_from_env",
    "بيكان_كونفيجوراتيون_ضبط_إعداد": "pecan.configuration.set_config",
    "بيكان_كونفيجوراتيون_كونف_فروم_قاموس": "pecan.configuration.conf_from_dict",
    "بيكان_كونفيجوراتيون_كونف_فروم_ملف": "pecan.configuration.conf_from_file",
    "بيكان_كونفيجوراتيون_ينيتكونف": "pecan.configuration.initconf",
    "بيكان_ماك_اب": "pecan.make_app",
    "بيكان_ميدليوار_ديبوج_ديبوج_ميدليوار": "pecan.middleware.debug.DebugMiddleware",
    "بيكان_ميدليوار_ريكورسيف_تشيك_فور_ريكورسيون_ميدليوار": "pecan.middleware.recursive.CheckForRecursionMiddleware",
    "بيكان_ميدليوار_ريكورسيف_ريكورسيف_ميدليوار": "pecan.middleware.recursive.RecursiveMiddleware",
    "بيكان_ميدليوار_ريكورسيف_ريكورسيون_لوب": "pecan.middleware.recursive.RecursionLoop",
    "بيكان_ميدليوار_ريكورسيف_فوروارد_ريكويست_استثناء": "pecan.middleware.recursive.ForwardRequestException",
    "بيكان_ميدليوار_ستاتيك_ستاتيك_ملف_ميدليوار": "pecan.middleware.static.StaticFileMiddleware",
    "بيكان_ميدليوار_ستاتيك_ستاتيك_ملف_ميدليوار_جلب_ديريكتوري_لودير": "pecan.middleware.static.StaticFileMiddleware.get_directory_loader",
    "بيكان_ميدليوار_ستاتيك_ملف_غلاف": "pecan.middleware.static.FileWrapper",
    "بيكان_ميدليوار_ستاتيك_ملف_غلاف_أغلق": "pecan.middleware.static.FileWrapper.close",
    "بيكان_ميدليوار_ستاتيك_هتب_تاريخ": "pecan.middleware.static.http_date",
    "بيكان_ميدليوار_ستاتيك_وراب_ملف": "pecan.middleware.static.wrap_file",
    "بيكان_ميدليوار_يروردوكومينت_خطأ_دوكومينت_ميدليوار": "pecan.middleware.errordocument.ErrorDocumentMiddleware",
    "بيكان_ميدليوار_يروردوكومينت_ستاتوس_بيرسيست": "pecan.middleware.errordocument.StatusPersist",
    "بيكان_هوكس_بيكان_هوك": "pecan.hooks.PecanHook",
    "بيكان_هوكس_بيكان_هوك_بعد": "pecan.hooks.PecanHook.after",
    "بيكان_هوكس_بيكان_هوك_عند_خطأ": "pecan.hooks.PecanHook.on_error",
    "بيكان_هوكس_بيكان_هوك_عند_راوت": "pecan.hooks.PecanHook.on_route",
    "بيكان_هوكس_بيكان_هوك_قبل": "pecan.hooks.PecanHook.before",
    "بيكان_هوكس_ترانساكتيون_هوك": "pecan.hooks.TransactionHook",
    "بيكان_هوكس_ترانساكتيون_هوك_بعد": "pecan.hooks.TransactionHook.after",
    "بيكان_هوكس_ترانساكتيون_هوك_عند_خطأ": "pecan.hooks.TransactionHook.on_error",
    "بيكان_هوكس_ترانساكتيون_هوك_عند_راوت": "pecan.hooks.TransactionHook.on_route",
    "بيكان_هوكس_ترانساكتيون_هوك_قبل": "pecan.hooks.TransactionHook.before",
    "بيكان_هوكس_ترانساكتيون_هوك_هل_ترانساكتيونال": "pecan.hooks.TransactionHook.is_transactional",
    "بيكان_هوكس_ريكويست_فيوير_هوك": "pecan.hooks.RequestViewerHook",
    "بيكان_هوكس_ريكويست_فيوير_هوك_بعد": "pecan.hooks.RequestViewerHook.after",
    "بيكان_هوكس_ريكويست_فيوير_هوك_جلب_كونترولير": "pecan.hooks.RequestViewerHook.get_controller",
    "بيكان_هوكس_ريكويست_فيوير_هوك_فورمات_هوكس": "pecan.hooks.RequestViewerHook.format_hooks",
    "بيكان_هوكس_هوك_كونترولير": "pecan.hooks.HookController",
    "بيكان_هوكس_هوك_كونترولير_ميتا": "pecan.hooks.HookControllerMeta",
    "بيكان_هوكس_والك_كونترولير": "pecan.hooks.walk_controller",
    "بيكان_وتيل_جيتارجسبيك": "pecan.util.getargspec",
    "بيكان_وتيل_يسكونترولير": "pecan.util.iscontroller",
}

PECAN_CONSTS = {
    "بيكان_سكافولدس_افتراضي_سكافولد": "pecan.scaffolds.DEFAULT_SCAFFOLD",
    "بيكان_كوماندس_إنشاء_افتراضي_سكافولد": "pecan.commands.create.DEFAULT_SCAFFOLD",
}

IMPORT_MODULES = ['pecan', 'pecan.commands.base', 'pecan.commands.create', 'pecan.commands.serve', 'pecan.commands.shell', 'pecan.compat', 'pecan.configuration', 'pecan.core', 'pecan.decorators', 'pecan.deploy', 'pecan.hooks', 'pecan.jsonify', 'pecan.log', 'pecan.middleware.debug', 'pecan.middleware.errordocument', 'pecan.middleware.recursive', 'pecan.middleware.static', 'pecan.rest', 'pecan.routing', 'pecan.scaffolds', 'pecan.secure', 'pecan.templating', 'pecan.util']
IMPORT_CHECK = r"(?<![\w.])(?:pecan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PECAN_HELP = [
    "# pecan - مكتبة pecan للغة APL",
]

_PECAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pecan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PECAN_CONSTS:
        return PECAN_CONSTS[word]
    if word in PECAN_FUNCS:
        return PECAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PECAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PECAN_TOKEN.sub(_pecan_replace, text)
