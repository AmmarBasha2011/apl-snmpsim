Last updated: 2026-12-06

# مكتبة snmpsim للغة APL

مكتبة snmpsim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `snmpsim`.

## التثبيت

```
عمار مكتبة تحميل snmpsim
```

أو من داخل مشروعك:

```apl
استورد snmpsim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `snmpsim`، فلازم تكون متسطبة:

```
pip install snmpsim
```

## الكلمات اللي بتضيفها

**194 عنصراً عربياً** (الدوال: 167، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سنمبسيم_جرامار_ساب_ساب_جرامار` | `snmpsim.grammar.sap.SapGrammar` | دالة |
| `سنمبسيم_جرامار_ساب_ساب_جرامار_بارس` | `snmpsim.grammar.sap.SapGrammar.parse` | دالة |
| `سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار` | `snmpsim.grammar.snmprec.SnmprecGrammar` | دالة |
| `سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_بارس` | `snmpsim.grammar.snmprec.SnmprecGrammar.parse` | دالة |
| `سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_بويلد` | `snmpsim.grammar.snmprec.SnmprecGrammar.build` | دالة |
| `سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_جلب_تاج_حسب_نوع` | `snmpsim.grammar.snmprec.SnmprecGrammar.get_tag_by_type` | دالة |
| `سنمبسيم_جرامار_سنمبريك_سنمبريك_جرامار_هيكسيفي_قيمة` | `snmpsim.grammar.snmprec.SnmprecGrammar.hexify_value` | دالة |
| `سنمبسيم_جرامار_فرّغ_فرّغ_جرامار` | `snmpsim.grammar.dump.DumpGrammar` | دالة |
| `سنمبسيم_جرامار_فرّغ_فرّغ_جرامار_بارس` | `snmpsim.grammar.dump.DumpGrammar.parse` | دالة |
| `سنمبسيم_جرامار_مجرد_مجرد_جرامار` | `snmpsim.grammar.abstract.AbstractGrammar` | دالة |
| `سنمبسيم_جرامار_مجرد_مجرد_جرامار_بارس` | `snmpsim.grammar.abstract.AbstractGrammar.parse` | دالة |
| `سنمبسيم_جرامار_مجرد_مجرد_جرامار_بويلد` | `snmpsim.grammar.abstract.AbstractGrammar.build` | دالة |
| `سنمبسيم_جرامار_مجرد_مجرد_جرامار_جلب_تاج_حسب_نوع` | `snmpsim.grammar.abstract.AbstractGrammar.get_tag_by_type` | دالة |
| `سنمبسيم_جرامار_مفك_مفك_جرامار` | `snmpsim.grammar.mvc.MvcGrammar` | دالة |
| `سنمبسيم_جرامار_والك_والك_جرامار` | `snmpsim.grammar.walk.WalkGrammar` | دالة |
| `سنمبسيم_جرامار_والك_والك_جرامار_بارس` | `snmpsim.grammar.walk.WalkGrammar.parse` | دالة |
| `سنمبسيم_خطأ_بروكين_ريكورد_خطأ` | `snmpsim.error.BrokenRecordError` | دالة |
| `سنمبسيم_خطأ_سنمبسيم_خطأ` | `snmpsim.error.SnmpsimError` | دالة |
| `سنمبسيم_خطأ_مور_بيانات_نوتيفيكاتيون` | `snmpsim.error.MoreDataNotification` | دالة |
| `سنمبسيم_خطأ_مور_بيانات_نوتيفيكاتيون_جلب` | `snmpsim.error.MoreDataNotification.get` | دالة |
| `سنمبسيم_خطأ_مور_بيانات_نوتيفيكاتيون_مفاتيح` | `snmpsim.error.MoreDataNotification.keys` | دالة |
| `سنمبسيم_خطأ_نو_بيانات_نوتيفيكاتيون` | `snmpsim.error.NoDataNotification` | دالة |
| `سنمبسيم_داتافيل_بروب_كونتيكست` | `snmpsim.datafile.probe_context` | دالة |
| `سنمبسيم_داتافيل_بروسيس_ديريكتوري` | `snmpsim.datafile.process_directory` | دالة |
| `سنمبسيم_داتافيل_بروسيس_سيملينك` | `snmpsim.datafile.process_symlink` | دالة |
| `سنمبسيم_داتافيل_بروسيس_ملف` | `snmpsim.datafile.process_file` | دالة |
| `سنمبسيم_داتافيل_بروسيس_ملف_يكستينسيون` | `snmpsim.datafile.process_file_extension` | دالة |
| `سنمبسيم_داتافيل_بيانات_ملف` | `snmpsim.datafile.DataFile` | دالة |
| `سنمبسيم_داتافيل_بيانات_ملف_أغلق` | `snmpsim.datafile.DataFile.close` | دالة |
| `سنمبسيم_داتافيل_بيانات_ملف_بروسيس_فار_بيندس` | `snmpsim.datafile.DataFile.process_var_binds` | دالة |
| `سنمبسيم_داتافيل_بيانات_ملف_جلب_هاندليس` | `snmpsim.datafile.DataFile.get_handles` | دالة |
| `سنمبسيم_داتافيل_بيانات_ملف_فهرس_نص` | `snmpsim.datafile.DataFile.index_text` | دالة |
| `سنمبسيم_داتافيل_جلب_بيانات_فيليس` | `snmpsim.datafile.get_data_files` | دالة |
| `سنمبسيم_داتافيل_مجرد_لياوت` | `snmpsim.datafile.AbstractLayout` | دالة |
| `سنمبسيم_دايمون_بريفيليجيس_من` | `snmpsim.daemon.PrivilegesOf` | دالة |
| `سنمبسيم_دايمون_دايمونيز` | `snmpsim.daemon.daemonize` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_أساس_أساس_ريبورتير` | `snmpsim.reporting.formats.base.BaseReporter` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_أساس_أساس_ريبورتير_حدّث_ميتريكس` | `snmpsim.reporting.formats.base.BaseReporter.update_metrics` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_أساس_أساس_ريبورتير_فلوش` | `snmpsim.reporting.formats.base.BaseReporter.flush` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير` | `snmpsim.reporting.formats.alljson.BaseJsonReporter` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_فلوش` | `snmpsim.reporting.formats.alljson.BaseJsonReporter.flush` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_فول_جسون_ريبورتير` | `snmpsim.reporting.formats.alljson.FullJsonReporter` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_فول_جسون_ريبورتير_حدّث_ميتريكس` | `snmpsim.reporting.formats.alljson.FullJsonReporter.update_metrics` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_كاميل_2_سناك` | `snmpsim.reporting.formats.alljson.camel2snake` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_مينيمال_جسون_ريبورتير` | `snmpsim.reporting.formats.alljson.MinimalJsonReporter` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_مينيمال_جسون_ريبورتير_حدّث_ميتريكس` | `snmpsim.reporting.formats.alljson.MinimalJsonReporter.update_metrics` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_نيستينج_قاموس` | `snmpsim.reporting.formats.alljson.NestingDict` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_ينسور_أساس_أنواع` | `snmpsim.reporting.formats.alljson.ensure_base_types` | دالة |
| `سنمبسيم_ريبورتينج_فورماتس_نول_نول_ريبورتير` | `snmpsim.reporting.formats.null.NullReporter` | دالة |
| `سنمبسيم_ريبورتينج_ماناجير_ريبورتينج_ماناجير` | `snmpsim.reporting.manager.ReportingManager` | دالة |
| `سنمبسيم_ريبورتينج_ماناجير_ريبورتينج_ماناجير_حدّث_ميتريكس` | `snmpsim.reporting.manager.ReportingManager.update_metrics` | دالة |
| `سنمبسيم_ريبورتينج_ماناجير_ريبورتينج_ماناجير_كونفيجور` | `snmpsim.reporting.manager.ReportingManager.configure` | دالة |
| `سنمبسيم_ريكورد_ساب_ساب_ريكورد` | `snmpsim.record.sap.SapRecord` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد` | `snmpsim.record.snmprec.SnmprecRecord` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_فورمات_قيمة` | `snmpsim.record.snmprec.SnmprecRecord.format_value` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_كويرك_قيمة` | `snmpsim.record.snmprec.SnmprecRecord.coerce_value` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_ونباك_تاج` | `snmpsim.record.snmprec.SnmprecRecord.unpack_tag` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_يفالوات_راو_نص` | `snmpsim.record.snmprec.SnmprecRecord.evaluate_raw_string` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_سنمبريك_ريكورد_يفالوات_قيمة` | `snmpsim.record.snmprec.SnmprecRecord.evaluate_value` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_كومبريسيد_سنمبريك_ريكورد` | `snmpsim.record.snmprec.CompressedSnmprecRecord` | دالة |
| `سنمبسيم_ريكورد_سنمبريك_كومبريسيد_سنمبريك_ريكورد_افتح` | `snmpsim.record.snmprec.CompressedSnmprecRecord.open` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس` | `snmpsim.record.search.database.RecordIndex` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_أغلق` | `snmpsim.record.search.database.RecordIndex.close` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_إنشاء` | `snmpsim.record.search.database.RecordIndex.create` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_افتح` | `snmpsim.record.search.database.RecordIndex.open` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_جلب_هاندليس` | `snmpsim.record.search.database.RecordIndex.get_handles` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_لوكوب` | `snmpsim.record.search.database.RecordIndex.lookup` | دالة |
| `سنمبسيم_ريكورد_سيرتش_داتاباس_ريكورد_فهرس_هل_افتح` | `snmpsim.record.search.database.RecordIndex.is_open` | دالة |
| `سنمبسيم_ريكورد_سيرتش_ملف_جد_يول` | `snmpsim.record.search.file.find_eol` | دالة |
| `سنمبسيم_ريكورد_سيرتش_ملف_جلب_ريكورد` | `snmpsim.record.search.file.get_record` | دالة |
| `سنمبسيم_ريكورد_سيرتش_ملف_سيرتش_ريكورد_حسب_ويد` | `snmpsim.record.search.file.search_record_by_oid` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد` | `snmpsim.record.dump.DumpRecord` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_فورمات` | `snmpsim.record.dump.DumpRecord.format` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_فورمات_قيمة` | `snmpsim.record.dump.DumpRecord.format_value` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_فورمات_ويد` | `snmpsim.record.dump.DumpRecord.format_oid` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_يفالوات` | `snmpsim.record.dump.DumpRecord.evaluate` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_يفالوات_قيمة` | `snmpsim.record.dump.DumpRecord.evaluate_value` | دالة |
| `سنمبسيم_ريكورد_فرّغ_فرّغ_ريكورد_يفالوات_ويد` | `snmpsim.record.dump.DumpRecord.evaluate_oid` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد` | `snmpsim.record.abstract.AbstractRecord` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_افتح` | `snmpsim.record.abstract.AbstractRecord.open` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_فورمات` | `snmpsim.record.abstract.AbstractRecord.format` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_فورمات_قيمة` | `snmpsim.record.abstract.AbstractRecord.format_value` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_فورمات_ويد` | `snmpsim.record.abstract.AbstractRecord.format_oid` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_يفالوات` | `snmpsim.record.abstract.AbstractRecord.evaluate` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_يفالوات_قيمة` | `snmpsim.record.abstract.AbstractRecord.evaluate_value` | دالة |
| `سنمبسيم_ريكورد_مجرد_مجرد_ريكورد_يفالوات_ويد` | `snmpsim.record.abstract.AbstractRecord.evaluate_oid` | دالة |
| `سنمبسيم_ريكورد_مفك_مفك_ريكورد` | `snmpsim.record.mvc.MvcRecord` | دالة |
| `سنمبسيم_ريكورد_والك_والك_ريكورد` | `snmpsim.record.walk.WalkRecord` | دالة |
| `سنمبسيم_سجل_تدفق_لوجير` | `snmpsim.log.StreamLogger` | دالة |
| `سنمبسيم_سجل_تدفق_لوجير_ينيت` | `snmpsim.log.StreamLogger.init` | دالة |
| `سنمبسيم_سجل_خطأ` | `snmpsim.log.error` | دالة |
| `سنمبسيم_سجل_ديبوج` | `snmpsim.log.debug` | دالة |
| `سنمبسيم_سجل_ستداوت_لوجير` | `snmpsim.log.StdoutLogger` | دالة |
| `سنمبسيم_سجل_ستدير_لوجير` | `snmpsim.log.StderrLogger` | دالة |
| `سنمبسيم_سجل_سيسلوج_لوجير` | `snmpsim.log.SyslogLogger` | دالة |
| `سنمبسيم_سجل_سيسلوج_لوجير_ينيت` | `snmpsim.log.SyslogLogger.init` | دالة |
| `سنمبسيم_سجل_ضبط_لوجير` | `snmpsim.log.set_logger` | دالة |
| `سنمبسيم_سجل_ضبط_ليفيل` | `snmpsim.log.set_level` | دالة |
| `سنمبسيم_سجل_مجرد_لوجير` | `snmpsim.log.AbstractLogger` | دالة |
| `سنمبسيم_سجل_مجرد_لوجير_ديك_يدينت` | `snmpsim.log.AbstractLogger.dec_ident` | دالة |
| `سنمبسيم_سجل_مجرد_لوجير_ينك_يدينت` | `snmpsim.log.AbstractLogger.inc_ident` | دالة |
| `سنمبسيم_سجل_مجرد_لوجير_ينيت` | `snmpsim.log.AbstractLogger.init` | دالة |
| `سنمبسيم_سجل_مسج` | `snmpsim.log.msg` | دالة |
| `سنمبسيم_سجل_معلومات` | `snmpsim.log.info` | دالة |
| `سنمبسيم_سجل_ملف_لوجير` | `snmpsim.log.FileLogger` | دالة |
| `سنمبسيم_سجل_ملف_لوجير_ينيت` | `snmpsim.log.FileLogger.init` | دالة |
| `سنمبسيم_سجل_نول_لوجير` | `snmpsim.log.NullLogger` | دالة |
| `سنمبسيم_سجل_نول_لوجير_ينيت` | `snmpsim.log.NullLogger.init` | دالة |
| `سنمبسيم_فارياتيون_بارس_مودوليس_خيارات` | `snmpsim.variation.parse_modules_options` | دالة |
| `سنمبسيم_فارياتيون_حمّل_فارياتيون_مودوليس` | `snmpsim.variation.load_variation_modules` | دالة |
| `سنمبسيم_فارياتيون_سنمبريك_ريكورد` | `snmpsim.variation.SnmprecRecord` | دالة |
| `سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين` | `snmpsim.variation.SnmprecRecordMixIn` | دالة |
| `سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين_فورمات_قيمة` | `snmpsim.variation.SnmprecRecordMixIn.format_value` | دالة |
| `سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين_يفالوات` | `snmpsim.variation.SnmprecRecordMixIn.evaluate` | دالة |
| `سنمبسيم_فارياتيون_سنمبريك_ريكورد_ميكس_ين_يفالوات_قيمة` | `snmpsim.variation.SnmprecRecordMixIn.evaluate_value` | دالة |
| `سنمبسيم_فارياتيون_كومبريسيد_سنمبريك_ريكورد` | `snmpsim.variation.CompressedSnmprecRecord` | دالة |
| `سنمبسيم_فارياتيون_ينيتياليز_فارياتيون_مودوليس` | `snmpsim.variation.initialize_variation_modules` | دالة |
| `سنمبسيم_كوماندس_بكاب_2_ريك_سنمبريك_ريكورد` | `snmpsim.commands.pcap2rec.SnmprecRecord` | دالة |
| `سنمبسيم_كوماندس_بكاب_2_ريك_سنمبريك_ريكورد_فورمات_قيمة` | `snmpsim.commands.pcap2rec.SnmprecRecord.format_value` | دالة |
| `سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف` | `snmpsim.commands.pcap2rec.CaptureFile` | دالة |
| `سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف_أغلق` | `snmpsim.commands.pcap2rec.CaptureFile.close` | دالة |
| `سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف_داتالينك` | `snmpsim.commands.pcap2rec.CaptureFile.datalink` | دالة |
| `سنمبسيم_كوماندس_بكاب_2_ريك_مين` | `snmpsim.commands.pcap2rec.main` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_التالي_كوماند_ريسبوندير` | `snmpsim.commands.responder.NextCommandResponder` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_التالي_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون` | `snmpsim.commands.responder.NextCommandResponder.handle_management_operation` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_بروب_هاش_كونتيكست` | `snmpsim.commands.responder.probe_hash_context` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_بولك_كوماند_ريسبوندير` | `snmpsim.commands.responder.BulkCommandResponder` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_بولك_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون` | `snmpsim.commands.responder.BulkCommandResponder.handle_management_operation` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_جلب_كوماند_ريسبوندير` | `snmpsim.commands.responder.GetCommandResponder` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_جلب_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون` | `snmpsim.commands.responder.GetCommandResponder.handle_management_operation` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_ضبط_كوماند_ريسبوندير` | `snmpsim.commands.responder.SetCommandResponder` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_ضبط_كوماند_ريسبوندير_هاندل_ماناجيمينت_وبيراتيون` | `snmpsim.commands.responder.SetCommandResponder.handle_management_operation` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_ليت_مين` | `snmpsim.commands.responder_lite.main` | دالة |
| `سنمبسيم_كوماندس_ريسبوندير_مين` | `snmpsim.commands.responder.main` | دالة |
| `سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد` | `snmpsim.commands.rec2rec.SnmprecRecord` | دالة |
| `سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد_ميكس_ين` | `snmpsim.commands.rec2rec.SnmprecRecordMixIn` | دالة |
| `سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد_ميكس_ين_فورمات_قيمة` | `snmpsim.commands.rec2rec.SnmprecRecordMixIn.formatValue` | دالة |
| `سنمبسيم_كوماندس_ريك_2_ريك_سنمبريك_ريكورد_ميكس_ين_يفالوات_قيمة` | `snmpsim.commands.rec2rec.SnmprecRecordMixIn.evaluateValue` | دالة |
| `سنمبسيم_كوماندس_ريك_2_ريك_كومبريسيد_سنمبريك_ريكورد` | `snmpsim.commands.rec2rec.CompressedSnmprecRecord` | دالة |
| `سنمبسيم_كوماندس_ريك_2_ريك_مين` | `snmpsim.commands.rec2rec.main` | دالة |
| `سنمبسيم_كوماندس_كمد_2_ريك_مين` | `snmpsim.commands.cmd2rec.main` | دالة |
| `سنمبسيم_كوماندس_لينت_تشيك_ريكورد` | `snmpsim.commands.lint.check_record` | دالة |
| `سنمبسيم_كوماندس_لينت_تشيك_ملف` | `snmpsim.commands.lint.check_file` | دالة |
| `سنمبسيم_كوماندس_لينت_جلب_ريكورد_نوع` | `snmpsim.commands.lint.get_record_type` | دالة |
| `سنمبسيم_كوماندس_لينت_جلب_فيليس` | `snmpsim.commands.lint.get_files` | دالة |
| `سنمبسيم_كوماندس_لينت_مين` | `snmpsim.commands.lint.main` | دالة |
| `سنمبسيم_كوماندس_ميب_2_ريك_مين` | `snmpsim.commands.mib2rec.main` | دالة |
| `سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير` | `snmpsim.controller.DataIndexInstrumController` | دالة |
| `سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_أضف_بيانات_ملف` | `snmpsim.controller.DataIndexInstrumController.add_data_file` | دالة |
| `سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_اقرأ_التالي_فاريابليس` | `snmpsim.controller.DataIndexInstrumController.read_next_variables` | دالة |
| `سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_اقرأ_فاريابليس` | `snmpsim.controller.DataIndexInstrumController.read_variables` | دالة |
| `سنمبسيم_كونترولير_بيانات_فهرس_ينستروم_كونترولير_اكتب_فاريابليس` | `snmpsim.controller.DataIndexInstrumController.write_variables` | دالة |
| `سنمبسيم_كونترولير_ميب_ينستروم_كونترولير` | `snmpsim.controller.MibInstrumController` | دالة |
| `سنمبسيم_كونترولير_ميب_ينستروم_كونترولير_اقرأ_التالي_فاريابليس` | `snmpsim.controller.MibInstrumController.read_next_variables` | دالة |
| `سنمبسيم_كونترولير_ميب_ينستروم_كونترولير_اقرأ_فاريابليس` | `snmpsim.controller.MibInstrumController.read_variables` | دالة |
| `سنمبسيم_كونترولير_ميب_ينستروم_كونترولير_اكتب_فاريابليس` | `snmpsim.controller.MibInstrumController.write_variables` | دالة |
| `سنمبسيم_وتيلس_تري_حمّل` | `snmpsim.utils.try_load` | دالة |
| `سنمبسيم_وتيلس_جلب_بولك_فار_بيندس` | `snmpsim.utils.get_bulk_var_binds` | دالة |
| `سنمبسيم_وتيلس_شغّل_ين_جديد_لوب` | `snmpsim.utils.run_in_new_loop` | دالة |
| `سنمبسيم_وتيلس_فار_بيند_حجم` | `snmpsim.utils.var_bind_size` | دالة |
| `سنمبسيم_وتيلس_قسّم` | `snmpsim.utils.split` | دالة |
| `سنمبسيم_وتيلس_هل_ينستاليد` | `snmpsim.utils.is_installed` | دالة |
| `سنمبسيم_يندبوينتس_I_بف_4_ترانسبورت_يندبوينتس` | `snmpsim.endpoints.IPv4TransportEndpoints` | دالة |
| `سنمبسيم_يندبوينتس_I_بف_6_ترانسبورت_يندبوينتس` | `snmpsim.endpoints.IPv6TransportEndpoints` | دالة |
| `سنمبسيم_يندبوينتس_بارس_يندبوينت` | `snmpsim.endpoints.parse_endpoint` | دالة |
| `سنمبسيم_يندبوينتس_ترانسبورت_يندبوينتس_أساس` | `snmpsim.endpoints.TransportEndpointsBase` | دالة |
| `سنمبسيم_يندبوينتس_ترانسبورت_يندبوينتس_أساس_أضف` | `snmpsim.endpoints.TransportEndpointsBase.add` | دالة |
| `سنمبسيم_داتافيل_SELF_LABEL` | `snmpsim.datafile.SELF_LABEL` | ثابت |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_برودوسير_UUID` | `snmpsim.reporting.formats.alljson.BaseJsonReporter.PRODUCER_UUID` | ثابت |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_ريبورتينج_بيريود` | `snmpsim.reporting.formats.alljson.BaseJsonReporter.REPORTING_PERIOD` | ثابت |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_ريبورتينج_فورمات` | `snmpsim.reporting.formats.alljson.BaseJsonReporter.REPORTING_FORMAT` | ثابت |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_أساس_جسون_ريبورتير_ريبورتينج_فيرسيون` | `snmpsim.reporting.formats.alljson.BaseJsonReporter.REPORTING_VERSION` | ثابت |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_فول_جسون_ريبورتير_ريبورتينج_فورمات` | `snmpsim.reporting.formats.alljson.FullJsonReporter.REPORTING_FORMAT` | ثابت |
| `سنمبسيم_ريبورتينج_فورماتس_الجسون_مينيمال_جسون_ريبورتير_ريبورتينج_فورمات` | `snmpsim.reporting.formats.alljson.MinimalJsonReporter.REPORTING_FORMAT` | ثابت |
| `سنمبسيم_سجل_LOG_DEBUG` | `snmpsim.log.LOG_DEBUG` | ثابت |
| `سنمبسيم_سجل_LOG_ERROR` | `snmpsim.log.LOG_ERROR` | ثابت |
| `سنمبسيم_سجل_LOG_INFO` | `snmpsim.log.LOG_INFO` | ثابت |
| `سنمبسيم_كوماندس_بكاب_2_ريك_ديسكريبتيون` | `snmpsim.commands.pcap2rec.DESCRIPTION` | ثابت |
| `سنمبسيم_كوماندس_بكاب_2_ريك_كابتور_ملف_بكابنج_MAGIC` | `snmpsim.commands.pcap2rec.CaptureFile.PCAPNG_MAGIC` | ثابت |
| `سنمبسيم_كوماندس_ريسبوندير_USM_سيكوريتي_MODEL` | `snmpsim.commands.responder.USM_SECURITY_MODEL` | ثابت |
| `سنمبسيم_كوماندس_ريسبوندير_V3_خيارات` | `snmpsim.commands.responder.V3_OPTIONS` | ثابت |
| `سنمبسيم_كوماندس_ريسبوندير_ديسكريبتيون` | `snmpsim.commands.responder.DESCRIPTION` | ثابت |
| `سنمبسيم_كوماندس_ريسبوندير_ليت_ديسكريبتيون` | `snmpsim.commands.responder_lite.DESCRIPTION` | ثابت |
| `سنمبسيم_كوماندس_ريك_2_ريك_ديسكريبتيون` | `snmpsim.commands.rec2rec.DESCRIPTION` | ثابت |
| `سنمبسيم_كوماندس_كمد_2_ريك_ديسكريبتيون` | `snmpsim.commands.cmd2rec.DESCRIPTION` | ثابت |
| `سنمبسيم_كوماندس_لينت_ERROR` | `snmpsim.commands.lint.ERROR` | ثابت |
| `سنمبسيم_كوماندس_لينت_ديسكريبتيون` | `snmpsim.commands.lint.DESCRIPTION` | ثابت |
| `سنمبسيم_كوماندس_لينت_وارنينج` | `snmpsim.commands.lint.WARNING` | ثابت |
| `سنمبسيم_كوماندس_ميب_2_ريك_ديسكريبتيون` | `snmpsim.commands.mib2rec.DESCRIPTION` | ثابت |
| `سنمبسيم_كونفدير_HOME` | `snmpsim.confdir.HOME` | ثابت |
| `سنمبسيم_وتيلس_MAX_ميساج_SIZE` | `snmpsim.utils.MAX_MESSAGE_SIZE` | ثابت |
| `سنمبسيم_وتيلس_TITLE` | `snmpsim.utils.TITLE` | ثابت |
| `سنمبسيم_وتيلس_USM_ميساج_ينفيلوب_SIZE` | `snmpsim.utils.USM_MESSAGE_ENVELOPE_SIZE` | ثابت |
| `سنمبسيم_وتيلس_ميساج_ينفيلوب_SIZE` | `snmpsim.utils.MESSAGE_ENVELOPE_SIZE` | ثابت |
