"""مولّد تلقائياً — مكتبة snmpsim لـ APL.

مكتبة snmpsim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snmpsim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNMPSIM_FUNCS = {
    "سنمبسيم_جرامار_ساب_ساب_جرامار": "snmpsim.grammar.sap.SapGrammar",
    "سنمبسيم_جرامار_ساب_ساب_جرامار_بارس": "snmpsim.grammar.sap.SapGrammar.parse",
    "سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار": "snmpsim.grammar.snmprec.SnmprecGrammar",
    "سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_بارس": "snmpsim.grammar.snmprec.SnmprecGrammar.parse",
    "سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_بويلد": "snmpsim.grammar.snmprec.SnmprecGrammar.build",
    "سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_جلب_تاج_حسب_نوع": "snmpsim.grammar.snmprec.SnmprecGrammar.get_tag_by_type",
    "سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_هيكسيفي_قيمة": "snmpsim.grammar.snmprec.SnmprecGrammar.hexify_value",
    "سنمبسيم_جرامار_فرّغ_فرّغ_جرامار": "snmpsim.grammar.dump.DumpGrammar",
    "سنمبسيم_جرامار_فرّغ_فرّغ_جرامار_بارس": "snmpsim.grammar.dump.DumpGrammar.parse",
    "سنمبسيم_جرامار_مجرد_مجرد_جرامار": "snmpsim.grammar.abstract.AbstractGrammar",
    "سنمبسيم_جرامار_مجرد_مجرد_جرامار_بارس": "snmpsim.grammar.abstract.AbstractGrammar.parse",
    "سنمبسيم_جرامار_مجرد_مجرد_جرامار_بويلد": "snmpsim.grammar.abstract.AbstractGrammar.build",
    "سنمبسيم_جرامار_مجرد_مجرد_جرامار_جلب_تاج_حسب_نوع": "snmpsim.grammar.abstract.AbstractGrammar.get_tag_by_type",
    "سنمبسيم_جرامار_مفك_مفك_جرامار": "snmpsim.grammar.mvc.MvcGrammar",
    "سنمبسيم_جرامار_والك_والك_جرامار": "snmpsim.grammar.walk.WalkGrammar",
    "سنمبسيم_جرامار_والك_والك_جرامار_بارس": "snmpsim.grammar.walk.WalkGrammar.parse",
    "سنمبسيم_خطأ_بروكين_ريكورد_خطأ": "snmpsim.error.BrokenRecordError",
    "سنمبسيم_خطأ_سنمبسيم_خطأ": "snmpsim.error.SnmpsimError",
    "سنمبسيم_خطأ_مور_بيانات_نوتيفيكاتيون": "snmpsim.error.MoreDataNotification",
    "سنمبسيم_خطأ_مور_بيانات_نوتيفيكاتيون_جلب": "snmpsim.error.MoreDataNotification.get",
    "سنمبسيم_خطأ_مور_بيانات_نوتيفيكاتيون_مفاتيح": "snmpsim.error.MoreDataNotification.keys",
    "سنمبسيم_خطأ_نو_بيانات_نوتيفيكاتيون": "snmpsim.error.NoDataNotification",
    "سنمبسيم_داتافيل_بروب_كونتيكست": "snmpsim.datafile.probe_context",
    "سنمبسيم_داتافيل_بروسيس_ديريكتوري": "snmpsim.datafile.process_directory",
    "سنمبسيم_داتافيل_بروسيس_سيملينك": "snmpsim.datafile.process_symlink",
    "سنمبسيم_داتافيل_بروسيس_ملف": "snmpsim.datafile.process_file",
    "سنمبسيم_داتافيل_بروسيس_ملف_يكستينسيون": "snmpsim.datafile.process_file_extension",
    "سنمبسيم_داتافيل_بيانات_ملف": "snmpsim.datafile.DataFile",
    "سنمبسيم_داتافيل_بيانات_ملف_أغلق": "snmpsim.datafile.DataFile.close",
    "سنمبسيم_داتافيل_بيانات_ملف_بروسيس_فار_بيندس": "snmpsim.datafile.DataFile.process_var_binds",
    "سنمبسيم_داتافيل_بيانات_ملف_جلب_هاندليس": "snmpsim.datafile.DataFile.get_handles",
    "سنمبسيم_داتافيل_بيانات_ملف_فهرس_نص": "snmpsim.datafile.DataFile.index_text",
    "سنمبسيم_داتافيل_جلب_بيانات_فيليس": "snmpsim.datafile.get_data_files",
    "سنمبسيم_داتافيل_مجرد_لياوت": "snmpsim.datafile.AbstractLayout",
    "سنمبسيم_دايمون_بريفيليجيس_من": "snmpsim.daemon.PrivilegesOf",
    "سنمبسيم_دايمون_دايمونيز": "snmpsim.daemon.daemonize",
    "سنمبسيم_ريبورتينج_فورماتس_أساس_أساس_ريبورتير": "snmpsim.reporting.formats.base.BaseReporter",
    "سنمبسيم_ريبورتينج_فورماتس_أساس_أساس_ريبورتير_حدّث_ميتريكس": "snmpsim.reporting.formats.base.BaseReporter.update_metrics",
    "سنمبسيم_ريبورتينج_فورماتس_أساس_أساس_ريبورتير_فلوش": "snmpsim.reporting.formats.base.BaseReporter.flush",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير": "snmpsim.reporting.formats.alljson.BaseJsonReporter",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_فلوش": "snmpsim.reporting.formats.alljson.BaseJsonReporter.flush",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_فول_جسون_ريبورتير": "snmpsim.reporting.formats.alljson.FullJsonReporter",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_فول_جسون_ريبورتير_حدّث_ميتريكس": "snmpsim.reporting.formats.alljson.FullJsonReporter.update_metrics",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_كاميل_2_سناك": "snmpsim.reporting.formats.alljson.camel2snake",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_مينيمال_جسون_ريبورتير": "snmpsim.reporting.formats.alljson.MinimalJsonReporter",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_مينيمال_جسون_ريبورتير_حدّث_ميتريكس": "snmpsim.reporting.formats.alljson.MinimalJsonReporter.update_metrics",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_نيستينج_قاموس": "snmpsim.reporting.formats.alljson.NestingDict",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_ينسور_أساس_أنواع": "snmpsim.reporting.formats.alljson.ensure_base_types",
    "سنمبسيم_ريبورتينج_فورماتس_نول_نول_ريبورتير": "snmpsim.reporting.formats.null.NullReporter",
    "سنمبسيم_ريبورتينج_ماناجير_ريبورتينج_ماناجير": "snmpsim.reporting.manager.ReportingManager",
    "سنمبسيم_ريبورتينج_ماناجير_ريبورتينج_ماناجير_حدّث_ميتريكس": "snmpsim.reporting.manager.ReportingManager.update_metrics",
    "سنمبسيم_ريبورتينج_ماناجير_ريبورتينج_ماناجير_كونفيجور": "snmpsim.reporting.manager.ReportingManager.configure",
    "سنمبسيم_ريكورد_ساب_ساب_ريكورد": "snmpsim.record.sap.SapRecord",
    "سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد": "snmpsim.record.snmprec.SnmprecRecord",
    "سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_فورمات_قيمة": "snmpsim.record.snmprec.SnmprecRecord.format_value",
    "سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_كويرك_قيمة": "snmpsim.record.snmprec.SnmprecRecord.coerce_value",
    "سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_ونباك_تاج": "snmpsim.record.snmprec.SnmprecRecord.unpack_tag",
    "سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_يفالوات_راو_نص": "snmpsim.record.snmprec.SnmprecRecord.evaluate_raw_string",
    "سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_يفالوات_قيمة": "snmpsim.record.snmprec.SnmprecRecord.evaluate_value",
    "سنمبسيم_ريكورد_سنمبريك_كومبريسيد_سنمبريك_ريكورد": "snmpsim.record.snmprec.CompressedSnmprecRecord",
    "سنمبسيم_ريكورد_سنمبريك_كومبريسيد_سنمبريك_ريكورد_افتح": "snmpsim.record.snmprec.CompressedSnmprecRecord.open",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس": "snmpsim.record.search.database.RecordIndex",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_أغلق": "snmpsim.record.search.database.RecordIndex.close",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_إنشاء": "snmpsim.record.search.database.RecordIndex.create",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_افتح": "snmpsim.record.search.database.RecordIndex.open",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_جلب_هاندليس": "snmpsim.record.search.database.RecordIndex.get_handles",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_لوكوب": "snmpsim.record.search.database.RecordIndex.lookup",
    "سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_هل_افتح": "snmpsim.record.search.database.RecordIndex.is_open",
    "سنمبسيم_ريكورد_سيرتش_ملف_جد_يول": "snmpsim.record.search.file.find_eol",
    "سنمبسيم_ريكورد_سيرتش_ملف_جلب_ريكورد": "snmpsim.record.search.file.get_record",
    "سنمبسيم_ريكورد_سيرتش_ملف_سيرتش_ريكورد_حسب_ويد": "snmpsim.record.search.file.search_record_by_oid",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد": "snmpsim.record.dump.DumpRecord",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_فورمات": "snmpsim.record.dump.DumpRecord.format",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_فورمات_قيمة": "snmpsim.record.dump.DumpRecord.format_value",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_فورمات_ويد": "snmpsim.record.dump.DumpRecord.format_oid",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_يفالوات": "snmpsim.record.dump.DumpRecord.evaluate",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_يفالوات_قيمة": "snmpsim.record.dump.DumpRecord.evaluate_value",
    "سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_يفالوات_ويد": "snmpsim.record.dump.DumpRecord.evaluate_oid",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد": "snmpsim.record.abstract.AbstractRecord",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_افتح": "snmpsim.record.abstract.AbstractRecord.open",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_فورمات": "snmpsim.record.abstract.AbstractRecord.format",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_فورمات_قيمة": "snmpsim.record.abstract.AbstractRecord.format_value",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_فورمات_ويد": "snmpsim.record.abstract.AbstractRecord.format_oid",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_يفالوات": "snmpsim.record.abstract.AbstractRecord.evaluate",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_يفالوات_قيمة": "snmpsim.record.abstract.AbstractRecord.evaluate_value",
    "سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_يفالوات_ويد": "snmpsim.record.abstract.AbstractRecord.evaluate_oid",
    "سنمبسيم_ريكورد_مفك_مفك_ريكورد": "snmpsim.record.mvc.MvcRecord",
    "سنمبسيم_ريكورد_والك_والك_ريكورد": "snmpsim.record.walk.WalkRecord",
    "سنمبسيم_سجل_تدفق_لوجير": "snmpsim.log.StreamLogger",
    "سنمبسيم_سجل_تدفق_لوجير_ينيت": "snmpsim.log.StreamLogger.init",
    "سنمبسيم_سجل_خطأ": "snmpsim.log.error",
    "سنمبسيم_سجل_ديبوج": "snmpsim.log.debug",
    "سنمبسيم_سجل_ستداوت_لوجير": "snmpsim.log.StdoutLogger",
    "سنمبسيم_سجل_ستدير_لوجير": "snmpsim.log.StderrLogger",
    "سنمبسيم_سجل_سيسلوج_لوجير": "snmpsim.log.SyslogLogger",
    "سنمبسيم_سجل_سيسلوج_لوجير_ينيت": "snmpsim.log.SyslogLogger.init",
    "سنمبسيم_سجل_ضبط_لوجير": "snmpsim.log.set_logger",
    "سنمبسيم_سجل_ضبط_ليفيل": "snmpsim.log.set_level",
    "سنمبسيم_سجل_مجرد_لوجير": "snmpsim.log.AbstractLogger",
    "سنمبسيم_سجل_مجرد_لوجير_ديك_يدينت": "snmpsim.log.AbstractLogger.dec_ident",
    "سنمبسيم_سجل_مجرد_لوجير_ينك_يدينت": "snmpsim.log.AbstractLogger.inc_ident",
    "سنمبسيم_سجل_مجرد_لوجير_ينيت": "snmpsim.log.AbstractLogger.init",
    "سنمبسيم_سجل_مسج": "snmpsim.log.msg",
    "سنمبسيم_سجل_معلومات": "snmpsim.log.info",
    "سنمبسيم_سجل_ملف_لوجير": "snmpsim.log.FileLogger",
    "سنمبسيم_سجل_ملف_لوجير_ينيت": "snmpsim.log.FileLogger.init",
    "سنمبسيم_سجل_نول_لوجير": "snmpsim.log.NullLogger",
    "سنمبسيم_سجل_نول_لوجير_ينيت": "snmpsim.log.NullLogger.init",
    "سنمبسيم_فارياتيون_بارس_مودوليس_خيارات": "snmpsim.variation.parse_modules_options",
    "سنمبسيم_فارياتيون_حمّل_فارياتيون_مودوليس": "snmpsim.variation.load_variation_modules",
    "سنمبسيم_فارياتيون_سنمبريك_ريكورد": "snmpsim.variation.SnmprecRecord",
    "سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين": "snmpsim.variation.SnmprecRecordMixIn",
    "سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين_فورمات_قيمة": "snmpsim.variation.SnmprecRecordMixIn.format_value",
    "سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين_يفالوات": "snmpsim.variation.SnmprecRecordMixIn.evaluate",
    "سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين_يفالوات_قيمة": "snmpsim.variation.SnmprecRecordMixIn.evaluate_value",
    "سنمبسيم_فارياتيون_كومبريسيد_سنمبريك_ريكورد": "snmpsim.variation.CompressedSnmprecRecord",
    "سنمبسيم_فارياتيون_ينيتياليز_فارياتيون_مودوليس": "snmpsim.variation.initialize_variation_modules",
    "سنمبسيم_كوماندس_بكاب_2_ريك_سنمبريك_ريكورد": "snmpsim.commands.pcap2rec.SnmprecRecord",
    "سنمبسيم_كوماندس_بكاب_2_ريك_سنمبريك_ريكورد_فورمات_قيمة": "snmpsim.commands.pcap2rec.SnmprecRecord.format_value",
    "سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف": "snmpsim.commands.pcap2rec.CaptureFile",
    "سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف_أغلق": "snmpsim.commands.pcap2rec.CaptureFile.close",
    "سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف_داتالينك": "snmpsim.commands.pcap2rec.CaptureFile.datalink",
    "سنمبسيم_كوماندس_بكاب_2_ريك_مين": "snmpsim.commands.pcap2rec.main",
    "سنمبسيم_كوماندس_ريسبوندير_التالي_كوماند_ريسبوندير": "snmpsim.commands.responder.NextCommandResponder",
    "سنمبسيم_كوماندس_ريسبوندير_التالي_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون": "snmpsim.commands.responder.NextCommandResponder.handle_management_operation",
    "سنمبسيم_كوماندس_ريسبوندير_بروب_هاش_كونتيكست": "snmpsim.commands.responder.probe_hash_context",
    "سنمبسيم_كوماندس_ريسبوندير_بولك_كوماند_ريسبوندير": "snmpsim.commands.responder.BulkCommandResponder",
    "سنمبسيم_كوماندس_ريسبوندير_بولك_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون": "snmpsim.commands.responder.BulkCommandResponder.handle_management_operation",
    "سنمبسيم_كوماندس_ريسبوندير_جلب_كوماند_ريسبوندير": "snmpsim.commands.responder.GetCommandResponder",
    "سنمبسيم_كوماندس_ريسبوندير_جلب_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون": "snmpsim.commands.responder.GetCommandResponder.handle_management_operation",
    "سنمبسيم_كوماندس_ريسبوندير_ضبط_كوماند_ريسبوندير": "snmpsim.commands.responder.SetCommandResponder",
    "سنمبسيم_كوماندس_ريسبوندير_ضبط_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون": "snmpsim.commands.responder.SetCommandResponder.handle_management_operation",
    "سنمبسيم_كوماندس_ريسبوندير_ليت_مين": "snmpsim.commands.responder_lite.main",
    "سنمبسيم_كوماندس_ريسبوندير_مين": "snmpsim.commands.responder.main",
    "سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد": "snmpsim.commands.rec2rec.SnmprecRecord",
    "سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد_ميكس_ين": "snmpsim.commands.rec2rec.SnmprecRecordMixIn",
    "سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد_ميكس_ين_فورمات_قيمة": "snmpsim.commands.rec2rec.SnmprecRecordMixIn.formatValue",
    "سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد_ميكس_ين_يفالوات_قيمة": "snmpsim.commands.rec2rec.SnmprecRecordMixIn.evaluateValue",
    "سنمبسيم_كوماندس_ريك_2_ريك_كومبريسيد_سنمبريك_ريكورد": "snmpsim.commands.rec2rec.CompressedSnmprecRecord",
    "سنمبسيم_كوماندس_ريك_2_ريك_مين": "snmpsim.commands.rec2rec.main",
    "سنمبسيم_كوماندس_كمد_2_ريك_مين": "snmpsim.commands.cmd2rec.main",
    "سنمبسيم_كوماندس_لينت_تشيك_ريكورد": "snmpsim.commands.lint.check_record",
    "سنمبسيم_كوماندس_لينت_تشيك_ملف": "snmpsim.commands.lint.check_file",
    "سنمبسيم_كوماندس_لينت_جلب_ريكورد_نوع": "snmpsim.commands.lint.get_record_type",
    "سنمبسيم_كوماندس_لينت_جلب_فيليس": "snmpsim.commands.lint.get_files",
    "سنمبسيم_كوماندس_لينت_مين": "snmpsim.commands.lint.main",
    "سنمبسيم_كوماندس_ميب_2_ريك_مين": "snmpsim.commands.mib2rec.main",
    "سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير": "snmpsim.controller.DataIndexInstrumController",
    "سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_أضف_بيانات_ملف": "snmpsim.controller.DataIndexInstrumController.add_data_file",
    "سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_اقرأ_التالي_فاريابليس": "snmpsim.controller.DataIndexInstrumController.read_next_variables",
    "سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_اقرأ_فاريابليس": "snmpsim.controller.DataIndexInstrumController.read_variables",
    "سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_اكتب_فاريابليس": "snmpsim.controller.DataIndexInstrumController.write_variables",
    "سنمبسيم_كونترولير_ميب_ينستروم_كونترولير": "snmpsim.controller.MibInstrumController",
    "سنمبسيم_كونترولير_ميب_ينستروم_كونترولير_اقرأ_التالي_فاريابليس": "snmpsim.controller.MibInstrumController.read_next_variables",
    "سنمبسيم_كونترولير_ميب_ينستروم_كونترولير_اقرأ_فاريابليس": "snmpsim.controller.MibInstrumController.read_variables",
    "سنمبسيم_كونترولير_ميب_ينستروم_كونترولير_اكتب_فاريابليس": "snmpsim.controller.MibInstrumController.write_variables",
    "سنمبسيم_وتيلس_تري_حمّل": "snmpsim.utils.try_load",
    "سنمبسيم_وتيلس_جلب_بولك_فار_بيندس": "snmpsim.utils.get_bulk_var_binds",
    "سنمبسيم_وتيلس_شغّل_ين_جديد_لوب": "snmpsim.utils.run_in_new_loop",
    "سنمبسيم_وتيلس_فار_بيند_حجم": "snmpsim.utils.var_bind_size",
    "سنمبسيم_وتيلس_قسّم": "snmpsim.utils.split",
    "سنمبسيم_وتيلس_هل_ينستاليد": "snmpsim.utils.is_installed",
    "سنمبسيم_يندبوينتس_I_بف_4_ترانسبورت_يندبوينتس": "snmpsim.endpoints.IPv4TransportEndpoints",
    "سنمبسيم_يندبوينتس_I_بف_6_ترانسبورت_يندبوينتس": "snmpsim.endpoints.IPv6TransportEndpoints",
    "سنمبسيم_يندبوينتس_بارس_يندبوينت": "snmpsim.endpoints.parse_endpoint",
    "سنمبسيم_يندبوينتس_ترانسبورت_يندبوينتس_أساس": "snmpsim.endpoints.TransportEndpointsBase",
    "سنمبسيم_يندبوينتس_ترانسبورت_يندبوينتس_أساس_أضف": "snmpsim.endpoints.TransportEndpointsBase.add",
}

SNMPSIM_CONSTS = {
    "سنمبسيم_داتافيل_SELF_LABEL": "snmpsim.datafile.SELF_LABEL",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_برودوسير_UUID": "snmpsim.reporting.formats.alljson.BaseJsonReporter.PRODUCER_UUID",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_ريبورتينج_بيريود": "snmpsim.reporting.formats.alljson.BaseJsonReporter.REPORTING_PERIOD",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_ريبورتينج_فورمات": "snmpsim.reporting.formats.alljson.BaseJsonReporter.REPORTING_FORMAT",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_ريبورتينج_فيرسيون": "snmpsim.reporting.formats.alljson.BaseJsonReporter.REPORTING_VERSION",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_فول_جسون_ريبورتير_ريبورتينج_فورمات": "snmpsim.reporting.formats.alljson.FullJsonReporter.REPORTING_FORMAT",
    "سنمبسيم_ريبورتينج_فورماتس_الجسون_مينيمال_جسون_ريبورتير_ريبورتينج_فورمات": "snmpsim.reporting.formats.alljson.MinimalJsonReporter.REPORTING_FORMAT",
    "سنمبسيم_سجل_LOG_DEBUG": "snmpsim.log.LOG_DEBUG",
    "سنمبسيم_سجل_LOG_ERROR": "snmpsim.log.LOG_ERROR",
    "سنمبسيم_سجل_LOG_INFO": "snmpsim.log.LOG_INFO",
    "سنمبسيم_كوماندس_بكاب_2_ريك_ديسكريبتيون": "snmpsim.commands.pcap2rec.DESCRIPTION",
    "سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف_بكابنج_MAGIC": "snmpsim.commands.pcap2rec.CaptureFile.PCAPNG_MAGIC",
    "سنمبسيم_كوماندس_ريسبوندير_USM_سيكوريتي_MODEL": "snmpsim.commands.responder.USM_SECURITY_MODEL",
    "سنمبسيم_كوماندس_ريسبوندير_V3_خيارات": "snmpsim.commands.responder.V3_OPTIONS",
    "سنمبسيم_كوماندس_ريسبوندير_ديسكريبتيون": "snmpsim.commands.responder.DESCRIPTION",
    "سنمبسيم_كوماندس_ريسبوندير_ليت_ديسكريبتيون": "snmpsim.commands.responder_lite.DESCRIPTION",
    "سنمبسيم_كوماندس_ريك_2_ريك_ديسكريبتيون": "snmpsim.commands.rec2rec.DESCRIPTION",
    "سنمبسيم_كوماندس_كمد_2_ريك_ديسكريبتيون": "snmpsim.commands.cmd2rec.DESCRIPTION",
    "سنمبسيم_كوماندس_لينت_ERROR": "snmpsim.commands.lint.ERROR",
    "سنمبسيم_كوماندس_لينت_ديسكريبتيون": "snmpsim.commands.lint.DESCRIPTION",
    "سنمبسيم_كوماندس_لينت_وارنينج": "snmpsim.commands.lint.WARNING",
    "سنمبسيم_كوماندس_ميب_2_ريك_ديسكريبتيون": "snmpsim.commands.mib2rec.DESCRIPTION",
    "سنمبسيم_كونفدير_HOME": "snmpsim.confdir.HOME",
    "سنمبسيم_وتيلس_MAX_ميساج_SIZE": "snmpsim.utils.MAX_MESSAGE_SIZE",
    "سنمبسيم_وتيلس_TITLE": "snmpsim.utils.TITLE",
    "سنمبسيم_وتيلس_USM_ميساج_ينفيلوب_SIZE": "snmpsim.utils.USM_MESSAGE_ENVELOPE_SIZE",
    "سنمبسيم_وتيلس_ميساج_ينفيلوب_SIZE": "snmpsim.utils.MESSAGE_ENVELOPE_SIZE",
}

IMPORT_MODULES = ['snmpsim', 'snmpsim.commands.cmd2rec', 'snmpsim.commands.lint', 'snmpsim.commands.mib2rec', 'snmpsim.commands.pcap2rec', 'snmpsim.commands.rec2rec', 'snmpsim.commands.responder', 'snmpsim.commands.responder_lite', 'snmpsim.confdir', 'snmpsim.controller', 'snmpsim.daemon', 'snmpsim.datafile', 'snmpsim.endpoints', 'snmpsim.error', 'snmpsim.grammar.abstract', 'snmpsim.grammar.dump', 'snmpsim.grammar.mvc', 'snmpsim.grammar.sap', 'snmpsim.grammar.snmprec', 'snmpsim.grammar.walk', 'snmpsim.log', 'snmpsim.record.abstract', 'snmpsim.record.dump', 'snmpsim.record.mvc', 'snmpsim.record.sap', 'snmpsim.record.search.database', 'snmpsim.record.search.file', 'snmpsim.record.snmprec', 'snmpsim.record.walk', 'snmpsim.reporting.formats.alljson', 'snmpsim.reporting.formats.base', 'snmpsim.reporting.formats.null', 'snmpsim.reporting.manager', 'snmpsim.utils', 'snmpsim.variation']
IMPORT_CHECK = r"(?<![\w.])(?:snmpsim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNMPSIM_HELP = [
    "# snmpsim - مكتبة snmpsim للغة APL",
]

_SNMPSIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snmpsim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNMPSIM_CONSTS:
        return SNMPSIM_CONSTS[word]
    if word in SNMPSIM_FUNCS:
        return SNMPSIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNMPSIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNMPSIM_TOKEN.sub(_snmpsim_replace, text)
