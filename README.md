Last updated: 2026-12-07

# مكتبة pecan للغة APL

مكتبة pecan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pecan`.

## التثبيت

```
عمار مكتبة تحميل pecan
```

أو من داخل مشروعك:

```apl
استورد pecan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pecan`، فلازم تكون متسطبة:

```
pip install pecan
```

## الكلمات اللي بتضيفها

**172 عنصراً عربياً** (الدوال: 170، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكان_تيمبلاتينج_جسون_رينديرير` | `pecan.templating.JsonRenderer` | دالة |
| `بيكان_تيمبلاتينج_جسون_رينديرير_ريندير` | `pecan.templating.JsonRenderer.render` | دالة |
| `بيكان_تيمبلاتينج_جينجا_رينديرير` | `pecan.templating.JinjaRenderer` | دالة |
| `بيكان_تيمبلاتينج_جينجا_رينديرير_ريندير` | `pecan.templating.JinjaRenderer.render` | دالة |
| `بيكان_تيمبلاتينج_رينديرير_فاكتوري` | `pecan.templating.RendererFactory` | دالة |
| `بيكان_تيمبلاتينج_رينديرير_فاكتوري_أضف_رينديريرس` | `pecan.templating.RendererFactory.add_renderers` | دالة |
| `بيكان_تيمبلاتينج_رينديرير_فاكتوري_افيلابل` | `pecan.templating.RendererFactory.available` | دالة |
| `بيكان_تيمبلاتينج_رينديرير_فاكتوري_جلب` | `pecan.templating.RendererFactory.get` | دالة |
| `بيكان_تيمبلاتينج_رينديرير_فاكتوري_مفاتيح` | `pecan.templating.RendererFactory.keys` | دالة |
| `بيكان_تيمبلاتينج_فورمات_جينجا_خطأ` | `pecan.templating.format_jinja_error` | دالة |
| `بيكان_تيمبلاتينج_فورمات_سطر_كونتيكست` | `pecan.templating.format_line_context` | دالة |
| `بيكان_تيمبلاتينج_فورمات_ماكو_خطأ` | `pecan.templating.format_mako_error` | دالة |
| `بيكان_تيمبلاتينج_ماكو_رينديرير` | `pecan.templating.MakoRenderer` | دالة |
| `بيكان_تيمبلاتينج_ماكو_رينديرير_ريندير` | `pecan.templating.MakoRenderer.render` | دالة |
| `بيكان_تيمبلاتينج_يكسترا_ناميسباك` | `pecan.templating.ExtraNamespace` | دالة |
| `بيكان_تيمبلاتينج_يكسترا_ناميسباك_حدّث` | `pecan.templating.ExtraNamespace.update` | دالة |
| `بيكان_تيمبلاتينج_يكسترا_ناميسباك_ماك_نس` | `pecan.templating.ExtraNamespace.make_ns` | دالة |
| `بيكان_جسونيفي_جسونيفي` | `pecan.jsonify.jsonify` | دالة |
| `بيكان_جسونيفي_جينيريك_JSON` | `pecan.jsonify.GenericJSON` | دالة |
| `بيكان_جسونيفي_جينيريك_JSON_افتراضي` | `pecan.jsonify.GenericJSON.default` | دالة |
| `بيكان_جسونيفي_جينيريك_فونكتيون_JSON` | `pecan.jsonify.GenericFunctionJSON` | دالة |
| `بيكان_جسونيفي_جينيريك_فونكتيون_JSON_افتراضي` | `pecan.jsonify.GenericFunctionJSON.default` | دالة |
| `بيكان_جسونيفي_ليجاسي_رو` | `pecan.jsonify.LegacyRow` | دالة |
| `بيكان_جسونيفي_ليجاسي_كورسور_نتيجة` | `pecan.jsonify.LegacyCursorResult` | دالة |
| `بيكان_جسونيفي_هل_ساوبجيكت` | `pecan.jsonify.is_saobject` | دالة |
| `بيكان_جسونيفي_ويث_وهين_نوع` | `pecan.jsonify.with_when_type` | دالة |
| `بيكان_جسونيفي_ينكود` | `pecan.jsonify.encode` | دالة |
| `بيكان_ديبلوي_ديبلوي` | `pecan.deploy.deploy` | دالة |
| `بيكان_ديكوراتورس_اكسيبت_نونكانونيكال` | `pecan.decorators.accept_noncanonical` | دالة |
| `بيكان_ديكوراتورس_بعد_اكتيون` | `pecan.decorators.after_action` | دالة |
| `بيكان_ديكوراتورس_بعد_رولباك` | `pecan.decorators.after_rollback` | دالة |
| `بيكان_ديكوراتورس_بعد_كوميت` | `pecan.decorators.after_commit` | دالة |
| `بيكان_ديكوراتورس_ترانساكتيونال` | `pecan.decorators.transactional` | دالة |
| `بيكان_ديكوراتورس_وهين_فور` | `pecan.decorators.when_for` | دالة |
| `بيكان_ديكوراتورس_يكسبوس` | `pecan.decorators.expose` | دالة |
| `بيكان_راوتينج_بيكان_نوت_فاوند` | `pecan.routing.PecanNotFound` | دالة |
| `بيكان_راوتينج_جد_وبجيكت` | `pecan.routing.find_object` | دالة |
| `بيكان_راوتينج_راوت` | `pecan.routing.route` | دالة |
| `بيكان_راوتينج_لوكوب_كونترولير` | `pecan.routing.lookup_controller` | دالة |
| `بيكان_راوتينج_نون_كانونيكال_مسار` | `pecan.routing.NonCanonicalPath` | دالة |
| `بيكان_راوتينج_هاندل_لوكوب_ترافيرسال` | `pecan.routing.handle_lookup_traversal` | دالة |
| `بيكان_ريست_ريست_كونترولير` | `pecan.rest.RestController` | دالة |
| `بيكان_سجل_كولور_فورماتير` | `pecan.log.ColorFormatter` | دالة |
| `بيكان_سجل_كولور_فورماتير_فورمات` | `pecan.log.ColorFormatter.format` | دالة |
| `بيكان_سكافولدس_أساس_سكافولد` | `pecan.scaffolds.BaseScaffold` | دالة |
| `بيكان_سكافولدس_انسخ_دير` | `pecan.scaffolds.copy_dir` | دالة |
| `بيكان_سكافولدس_بيكان_سكافولد` | `pecan.scaffolds.PecanScaffold` | دالة |
| `بيكان_سكافولدس_بيكان_سكافولد_انسخ_إلى` | `pecan.scaffolds.PecanScaffold.copy_to` | دالة |
| `بيكان_سكافولدس_بيكان_سكافولد_نورماليز_اوتبوت_دير` | `pecan.scaffolds.PecanScaffold.normalize_output_dir` | دالة |
| `بيكان_سكافولدس_بيكان_سكافولد_نورماليز_بكج_اسم` | `pecan.scaffolds.PecanScaffold.normalize_pkg_name` | دالة |
| `بيكان_سكافولدس_ريست_API_سكافولد` | `pecan.scaffolds.RestAPIScaffold` | دالة |
| `بيكان_سكافولدس_ريندير_تيمبلات` | `pecan.scaffolds.render_template` | دالة |
| `بيكان_سكافولدس_سوبستيتوت_فيلينام` | `pecan.scaffolds.substitute_filename` | دالة |
| `بيكان_سكافولدس_ماكيديرس` | `pecan.scaffolds.makedirs` | دالة |
| `بيكان_سيكور_سيكور` | `pecan.secure.secure` | دالة |
| `بيكان_سيكور_سيكور_كونترولير` | `pecan.secure.SecureController` | دالة |
| `بيكان_سيكور_سيكور_كونترولير_أساس` | `pecan.secure.SecureControllerBase` | دالة |
| `بيكان_سيكور_سيكور_كونترولير_أساس_تشيك_بيرميسيونس` | `pecan.secure.SecureControllerBase.check_permissions` | دالة |
| `بيكان_سيكور_سيكور_كونترولير_ميتا` | `pecan.secure.SecureControllerMeta` | دالة |
| `بيكان_سيكور_كروس_باونداري` | `pecan.secure.cross_boundary` | دالة |
| `بيكان_سيكور_هاندل_سيكوريتي` | `pecan.secure.handle_security` | دالة |
| `بيكان_سيكور_ونلوكيد` | `pecan.secure.unlocked` | دالة |
| `بيكان_كور_ابورت` | `pecan.core.abort` | دالة |
| `بيكان_كور_بروكسي` | `pecan.core.proxy` | دالة |
| `بيكان_كور_بيكان` | `pecan.core.Pecan` | دالة |
| `بيكان_كور_بيكان_أساس` | `pecan.core.PecanBase` | دالة |
| `بيكان_كور_بيكان_أساس_جد_كونترولير` | `pecan.core.PecanBase.find_controller` | دالة |
| `بيكان_كور_بيكان_أساس_جلب_ارجس` | `pecan.core.PecanBase.get_args` | دالة |
| `بيكان_كور_بيكان_أساس_ديتيرمين_هوكس` | `pecan.core.PecanBase.determine_hooks` | دالة |
| `بيكان_كور_بيكان_أساس_راوت` | `pecan.core.PecanBase.route` | دالة |
| `بيكان_كور_بيكان_أساس_ريندير` | `pecan.core.PecanBase.render` | دالة |
| `بيكان_كور_بيكان_أساس_هاندل_هوكس` | `pecan.core.PecanBase.handle_hooks` | دالة |
| `بيكان_كور_بيكان_أساس_ينفوك_كونترولير` | `pecan.core.PecanBase.invoke_controller` | دالة |
| `بيكان_كور_بيكان_جد_كونترولير` | `pecan.core.Pecan.find_controller` | دالة |
| `بيكان_كور_بيكان_هاندل_هوكس` | `pecan.core.Pecan.handle_hooks` | دالة |
| `بيكان_كور_بيكان_ينيت_كونتيكست_لوكال` | `pecan.core.Pecan.init_context_local` | دالة |
| `بيكان_كور_حمّل_اب` | `pecan.core.load_app` | دالة |
| `بيكان_كور_راوتينج_حالة` | `pecan.core.RoutingState` | دالة |
| `بيكان_كور_ريديريكت` | `pecan.core.redirect` | دالة |
| `بيكان_كور_ريسبونس` | `pecan.core.Response` | دالة |
| `بيكان_كور_ريكويست` | `pecan.core.Request` | دالة |
| `بيكان_كور_ريندير` | `pecan.core.render` | دالة |
| `بيكان_كور_وفيريد_تيمبلات` | `pecan.core.override_template` | دالة |
| `بيكان_كور_يكسبليسيت_بيكان` | `pecan.core.ExplicitPecan` | دالة |
| `بيكان_كور_يكسبليسيت_بيكان_جلب_ارجس` | `pecan.core.ExplicitPecan.get_args` | دالة |
| `بيكان_كوماندس_أساس_أساس_كوماند` | `pecan.commands.base.BaseCommand` | دالة |
| `بيكان_كوماندس_أساس_أساس_كوماند_بارينت` | `pecan.commands.base.BaseCommandParent` | دالة |
| `بيكان_كوماندس_أساس_أساس_كوماند_بارينت_حمّل_اب` | `pecan.commands.base.BaseCommandParent.load_app` | دالة |
| `بيكان_كوماندس_أساس_أساس_كوماند_بارينت_شغّل` | `pecan.commands.base.BaseCommandParent.run` | دالة |
| `بيكان_كوماندس_أساس_أساس_كوماند_ميتا` | `pecan.commands.base.BaseCommandMeta` | دالة |
| `بيكان_كوماندس_أساس_كوماند_رونير` | `pecan.commands.base.CommandRunner` | دالة |
| `بيكان_كوماندس_أساس_كوماند_رونير_بارس_سوب_كوماندس` | `pecan.commands.base.CommandRunner.parse_sub_commands` | دالة |
| `بيكان_كوماندس_أساس_كوماند_رونير_شغّل` | `pecan.commands.base.CommandRunner.run` | دالة |
| `بيكان_كوماندس_أساس_كوماند_رونير_هاندل_كوماند_سطر` | `pecan.commands.base.CommandRunner.handle_command_line` | دالة |
| `بيكان_كوماندس_أساس_كوماند_ماناجير` | `pecan.commands.base.CommandManager` | دالة |
| `بيكان_كوماندس_أساس_كوماند_ماناجير_أضف` | `pecan.commands.base.CommandManager.add` | دالة |
| `بيكان_كوماندس_أساس_كوماند_ماناجير_حمّل_كوماندس` | `pecan.commands.base.CommandManager.load_commands` | دالة |
| `بيكان_كوماندس_أساس_هيلبفول_ارجومينت_بارسير` | `pecan.commands.base.HelpfulArgumentParser` | دالة |
| `بيكان_كوماندس_أساس_هيلبفول_ارجومينت_بارسير_خطأ` | `pecan.commands.base.HelpfulArgumentParser.error` | دالة |
| `بيكان_كوماندس_إنشاء_إنشاء_كوماند` | `pecan.commands.create.CreateCommand` | دالة |
| `بيكان_كوماندس_إنشاء_إنشاء_كوماند_شغّل` | `pecan.commands.create.CreateCommand.run` | دالة |
| `بيكان_كوماندس_إنشاء_سكافولد_ماناجير` | `pecan.commands.create.ScaffoldManager` | دالة |
| `بيكان_كوماندس_إنشاء_سكافولد_ماناجير_أضف` | `pecan.commands.create.ScaffoldManager.add` | دالة |
| `بيكان_كوماندس_إنشاء_سكافولد_ماناجير_حمّل_سكافولدس` | `pecan.commands.create.ScaffoldManager.load_scaffolds` | دالة |
| `بيكان_كوماندس_سيرف_بيكان_WSGI_ريكويست_هاندلير` | `pecan.commands.serve.PecanWSGIRequestHandler` | دالة |
| `بيكان_كوماندس_سيرف_بيكان_WSGI_ريكويست_هاندلير_سجل_ميساج` | `pecan.commands.serve.PecanWSGIRequestHandler.log_message` | دالة |
| `بيكان_كوماندس_سيرف_جونيكورن_شغّل` | `pecan.commands.serve.gunicorn_run` | دالة |
| `بيكان_كوماندس_سيرف_سيرف_كوماند` | `pecan.commands.serve.ServeCommand` | دالة |
| `بيكان_كوماندس_سيرف_سيرف_كوماند_إنشاء_سوبروسيس` | `pecan.commands.serve.ServeCommand.create_subprocess` | دالة |
| `بيكان_كوماندس_سيرف_سيرف_كوماند_باثس_إلى_مونيتور` | `pecan.commands.serve.ServeCommand.paths_to_monitor` | دالة |
| `بيكان_كوماندس_سيرف_سيرف_كوماند_سيرف` | `pecan.commands.serve.ServeCommand.serve` | دالة |
| `بيكان_كوماندس_سيرف_سيرف_كوماند_شغّل` | `pecan.commands.serve.ServeCommand.run` | دالة |
| `بيكان_كوماندس_سيرف_سيرف_كوماند_واتش_اند_سباون` | `pecan.commands.serve.ServeCommand.watch_and_spawn` | دالة |
| `بيكان_كوماندس_شيل_B_بيثون_شيل` | `pecan.commands.shell.BPythonShell` | دالة |
| `بيكان_كوماندس_شيل_B_بيثون_شيل_ينفوك` | `pecan.commands.shell.BPythonShell.invoke` | دالة |
| `بيكان_كوماندس_شيل_I_بيثون_شيل` | `pecan.commands.shell.IPythonShell` | دالة |
| `بيكان_كوماندس_شيل_I_بيثون_شيل_ينفوك` | `pecan.commands.shell.IPythonShell.invoke` | دالة |
| `بيكان_كوماندس_شيل_شيل_كوماند` | `pecan.commands.shell.ShellCommand` | دالة |
| `بيكان_كوماندس_شيل_شيل_كوماند_حمّل_موديل` | `pecan.commands.shell.ShellCommand.load_model` | دالة |
| `بيكان_كوماندس_شيل_شيل_كوماند_شغّل` | `pecan.commands.shell.ShellCommand.run` | دالة |
| `بيكان_كوماندس_شيل_شيل_كوماند_ينفوك_شيل` | `pecan.commands.shell.ShellCommand.invoke_shell` | دالة |
| `بيكان_كوماندس_شيل_ناتيف_بيثون_شيل` | `pecan.commands.shell.NativePythonShell` | دالة |
| `بيكان_كوماندس_شيل_ناتيف_بيثون_شيل_ينفوك` | `pecan.commands.shell.NativePythonShell.invoke` | دالة |
| `بيكان_كومبات_جيتارجسبيك` | `pecan.compat.getargspec` | دالة |
| `بيكان_كومبات_هل_باوند_ميثود` | `pecan.compat.is_bound_method` | دالة |
| `بيكان_كونفيجوراتيون_إعداد` | `pecan.configuration.Config` | دالة |
| `بيكان_كونفيجوراتيون_إعداد_إلى_قاموس` | `pecan.configuration.Config.to_dict` | دالة |
| `بيكان_كونفيجوراتيون_إعداد_جلب` | `pecan.configuration.Config.get` | دالة |
| `بيكان_كونفيجوراتيون_إعداد_حدّث` | `pecan.configuration.Config.update` | دالة |
| `بيكان_كونفيجوراتيون_إعداد_قاموس` | `pecan.configuration.ConfigDict` | دالة |
| `بيكان_كونفيجوراتيون_إعداد_يمبتي` | `pecan.configuration.Config.empty` | دالة |
| `بيكان_كونفيجوراتيون_جلب_كونف_مسار_فروم_ينف` | `pecan.configuration.get_conf_path_from_env` | دالة |
| `بيكان_كونفيجوراتيون_ضبط_إعداد` | `pecan.configuration.set_config` | دالة |
| `بيكان_كونفيجوراتيون_كونف_فروم_قاموس` | `pecan.configuration.conf_from_dict` | دالة |
| `بيكان_كونفيجوراتيون_كونف_فروم_ملف` | `pecan.configuration.conf_from_file` | دالة |
| `بيكان_كونفيجوراتيون_ينيتكونف` | `pecan.configuration.initconf` | دالة |
| `بيكان_ماك_اب` | `pecan.make_app` | دالة |
| `بيكان_ميدليوار_ديبوج_ديبوج_ميدليوار` | `pecan.middleware.debug.DebugMiddleware` | دالة |
| `بيكان_ميدليوار_ريكورسيف_تشيك_فور_ريكورسيون_ميدليوار` | `pecan.middleware.recursive.CheckForRecursionMiddleware` | دالة |
| `بيكان_ميدليوار_ريكورسيف_ريكورسيف_ميدليوار` | `pecan.middleware.recursive.RecursiveMiddleware` | دالة |
| `بيكان_ميدليوار_ريكورسيف_ريكورسيون_لوب` | `pecan.middleware.recursive.RecursionLoop` | دالة |
| `بيكان_ميدليوار_ريكورسيف_فوروارد_ريكويست_استثناء` | `pecan.middleware.recursive.ForwardRequestException` | دالة |
| `بيكان_ميدليوار_ستاتيك_ستاتيك_ملف_ميدليوار` | `pecan.middleware.static.StaticFileMiddleware` | دالة |
| `بيكان_ميدليوار_ستاتيك_ستاتيك_ملف_ميدليوار_جلب_ديريكتوري_لودير` | `pecan.middleware.static.StaticFileMiddleware.get_directory_loader` | دالة |
| `بيكان_ميدليوار_ستاتيك_ملف_غلاف` | `pecan.middleware.static.FileWrapper` | دالة |
| `بيكان_ميدليوار_ستاتيك_ملف_غلاف_أغلق` | `pecan.middleware.static.FileWrapper.close` | دالة |
| `بيكان_ميدليوار_ستاتيك_هتب_تاريخ` | `pecan.middleware.static.http_date` | دالة |
| `بيكان_ميدليوار_ستاتيك_وراب_ملف` | `pecan.middleware.static.wrap_file` | دالة |
| `بيكان_ميدليوار_يروردوكومينت_خطأ_دوكومينت_ميدليوار` | `pecan.middleware.errordocument.ErrorDocumentMiddleware` | دالة |
| `بيكان_ميدليوار_يروردوكومينت_ستاتوس_بيرسيست` | `pecan.middleware.errordocument.StatusPersist` | دالة |
| `بيكان_هوكس_بيكان_هوك` | `pecan.hooks.PecanHook` | دالة |
| `بيكان_هوكس_بيكان_هوك_بعد` | `pecan.hooks.PecanHook.after` | دالة |
| `بيكان_هوكس_بيكان_هوك_عند_خطأ` | `pecan.hooks.PecanHook.on_error` | دالة |
| `بيكان_هوكس_بيكان_هوك_عند_راوت` | `pecan.hooks.PecanHook.on_route` | دالة |
| `بيكان_هوكس_بيكان_هوك_قبل` | `pecan.hooks.PecanHook.before` | دالة |
| `بيكان_هوكس_ترانساكتيون_هوك` | `pecan.hooks.TransactionHook` | دالة |
| `بيكان_هوكس_ترانساكتيون_هوك_بعد` | `pecan.hooks.TransactionHook.after` | دالة |
| `بيكان_هوكس_ترانساكتيون_هوك_عند_خطأ` | `pecan.hooks.TransactionHook.on_error` | دالة |
| `بيكان_هوكس_ترانساكتيون_هوك_عند_راوت` | `pecan.hooks.TransactionHook.on_route` | دالة |
| `بيكان_هوكس_ترانساكتيون_هوك_قبل` | `pecan.hooks.TransactionHook.before` | دالة |
| `بيكان_هوكس_ترانساكتيون_هوك_هل_ترانساكتيونال` | `pecan.hooks.TransactionHook.is_transactional` | دالة |
| `بيكان_هوكس_ريكويست_فيوير_هوك` | `pecan.hooks.RequestViewerHook` | دالة |
| `بيكان_هوكس_ريكويست_فيوير_هوك_بعد` | `pecan.hooks.RequestViewerHook.after` | دالة |
| `بيكان_هوكس_ريكويست_فيوير_هوك_جلب_كونترولير` | `pecan.hooks.RequestViewerHook.get_controller` | دالة |
| `بيكان_هوكس_ريكويست_فيوير_هوك_فورمات_هوكس` | `pecan.hooks.RequestViewerHook.format_hooks` | دالة |
| `بيكان_هوكس_هوك_كونترولير` | `pecan.hooks.HookController` | دالة |
| `بيكان_هوكس_هوك_كونترولير_ميتا` | `pecan.hooks.HookControllerMeta` | دالة |
| `بيكان_هوكس_والك_كونترولير` | `pecan.hooks.walk_controller` | دالة |
| `بيكان_وتيل_جيتارجسبيك` | `pecan.util.getargspec` | دالة |
| `بيكان_وتيل_يسكونترولير` | `pecan.util.iscontroller` | دالة |
| `بيكان_سكافولدس_افتراضي_سكافولد` | `pecan.scaffolds.DEFAULT_SCAFFOLD` | ثابت |
| `بيكان_كوماندس_إنشاء_افتراضي_سكافولد` | `pecan.commands.create.DEFAULT_SCAFFOLD` | ثابت |
