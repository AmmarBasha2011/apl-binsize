"""مولّد تلقائياً — مكتبة binsize لـ APL.

مكتبة binsize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية binsize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BINSIZE_FUNCS = {
    "بينسيز_بلوجينس_إحصاءات_إحصاءات_بلوجين": "binsize.plugins.statistics.StatisticsPlugin",
    "بينسيز_بلوجينس_إحصاءات_إحصاءات_بلوجين_جلب": "binsize.plugins.statistics.StatisticsPlugin.get",
    "بينسيز_بلوجينس_إحصاءات_إحصاءات_بلوجين_شو": "binsize.plugins.statistics.StatisticsPlugin.show",
    "بينسيز_بلوجينس_إحصاءات_إحصاءات_بلوجين_شو_بيانات_ويث_كاتيجوريس": "binsize.plugins.statistics.StatisticsPlugin.show_data_with_categories",
    "بينسيز_بلوجينس_إحصاءات_كاتيجوري_إحصاءات": "binsize.plugins.statistics.CategoryStatistics",
    "بينسيز_بلوجينس_إحصاءات_كاتيجوري_إحصاءات_فورمات": "binsize.plugins.statistics.CategoryStatistics.format",
    "بينسيز_بلوجينس_إحصاءات_كاتيجوري_رو": "binsize.plugins.statistics.CategoryRow",
    "بينسيز_بلوجينس_إحصاءات_كاتيجوري_رو_فورمات": "binsize.plugins.statistics.CategoryRow.format",
    "بينسيز_بلوجينس_حجم_تري_اتاتش": "binsize.plugins.size_tree.attach",
    "بينسيز_بلوجينس_حجم_تري_بريتي_برينت": "binsize.plugins.size_tree.pretty_print",
    "بينسيز_بلوجينس_حجم_تري_جلب_افتراضي_تري": "binsize.plugins.size_tree.get_default_tree",
    "بينسيز_بلوجينس_حجم_تري_جلب_دير_حجم": "binsize.plugins.size_tree.get_dir_size",
    "بينسيز_بلوجينس_حجم_تري_جلب_ملف": "binsize.plugins.size_tree.get_file",
    "بينسيز_بلوجينس_حجم_تري_جلب_ملف_سيزيس": "binsize.plugins.size_tree.get_file_sizes",
    "بينسيز_بلوجينس_حجم_تري_حجم_تري_بلوجين": "binsize.plugins.size_tree.SizeTreePlugin",
    "بينسيز_بلوجينس_حجم_تري_حجم_تري_بلوجين_جلب": "binsize.plugins.size_tree.SizeTreePlugin.get",
    "بينسيز_بلوجينس_حجم_تري_حجم_تري_بلوجين_شو": "binsize.plugins.size_tree.SizeTreePlugin.show",
    "بينسيز_بلوجينس_حجم_تري_ملف": "binsize.plugins.size_tree.File",
    "بينسيز_سيتينجس_جلب": "binsize.settings.get",
    "بينسيز_سيتينجس_جلب_سيتينجس": "binsize.settings.get_settings",
    "بينسيز_سيتينجس_حدّث_سيتينجس": "binsize.settings.update_settings",
    "بينسيز_سيتينجس_ريسولف_فاريابليس": "binsize.settings.resolve_variables",
    "بينسيز_سيتينجس_ضبط_روت_دير": "binsize.settings.set_root_dir",
    "بينسيز_كلي_بويلد_بويلد_بيناري": "binsize.cli.build.build_binary",
    "بينسيز_كلي_كوميت_جلب_بريفياوس_كوميت_هاش": "binsize.cli.commit.get_previous_commit_hash",
    "بينسيز_كلي_هيستوري_إنشاء_بيناريس": "binsize.cli.history.create_binaries",
    "بينسيز_كلي_هيستوري_ار_ثير_لوكال_تشانجيس": "binsize.cli.history.are_there_local_changes",
    "بينسيز_كلي_هيستوري_اناليز_سيزيس": "binsize.cli.history.analyze_sizes",
    "بينسيز_كلي_هيستوري_بويلد_اند_رينام_فو": "binsize.cli.history.build_and_rename_fw",
    "بينسيز_كلي_هيستوري_تشانج_إلى_كوميت_اند_باك": "binsize.cli.history.change_to_commit_and_back",
    "بينسيز_كلي_هيستوري_جلب_فو_مسار": "binsize.cli.history.get_fw_path",
    "بينسيز_كلي_هيستوري_جلب_كورينت_برانتش_اسم": "binsize.cli.history.get_current_branch_name",
    "بينسيز_كلي_هيستوري_جلب_كورينت_كوميت_هاش": "binsize.cli.history.get_current_commit_hash",
    "بينسيز_كلي_هيستوري_جلب_كوميت_تاريخ": "binsize.cli.history.get_commit_date",
    "بينسيز_كلي_هيستوري_جلب_كوميت_تيميستامب": "binsize.cli.history.get_commit_timestamp",
    "بينسيز_كلي_هيستوري_جلب_كوميت_هاشيس": "binsize.cli.history.get_commit_hashes",
    "بينسيز_كلي_هيستوري_جينيرات_هاشيس_فروم_باست": "binsize.cli.history.generate_hashes_from_past",
    "بينسيز_كلي_هيستوري_شغّل_كمد": "binsize.cli.history.run_cmd",
    "بينسيز_ليب_ابي_بويلد_ديفينيتيون_لودير_API": "binsize.lib.api.BuildDefinitionLoaderAPI",
    "بينسيز_ليب_ابي_بويلد_ديفينيتيون_لودير_API_جلب": "binsize.lib.api.BuildDefinitionLoaderAPI.get",
    "بينسيز_ليب_ابي_بويلد_ديفينيتيون_لودير_API_حمّل": "binsize.lib.api.BuildDefinitionLoaderAPI.load",
    "بينسيز_ليب_ابي_بيانات_رو": "binsize.lib.api.DataRow",
    "بينسيز_ليب_ابي_بيانات_رو_فورمات": "binsize.lib.api.DataRow.format",
    "بينسيز_ليب_ابي_بيانات_رو_يد": "binsize.lib.api.DataRow.id",
    "بينسيز_ليب_ابي_بيناري_حجم_API": "binsize.lib.api.BinarySizeAPI",
    "بينسيز_ليب_ابي_بيناري_حجم_API_أضف_باسيك_معلومات": "binsize.lib.api.BinarySizeAPI.add_basic_info",
    "بينسيز_ليب_ابي_بيناري_حجم_API_أضف_ديفينيتيونس": "binsize.lib.api.BinarySizeAPI.add_definitions",
    "بينسيز_ليب_ابي_بيناري_حجم_API_اجريجات": "binsize.lib.api.BinarySizeAPI.aggregate",
    "بينسيز_ليب_ابي_بيناري_حجم_API_جلب": "binsize.lib.api.BinarySizeAPI.get",
    "بينسيز_ليب_ابي_بيناري_حجم_API_جلب_حجم": "binsize.lib.api.BinarySizeAPI.get_size",
    "بينسيز_ليب_ابي_بيناري_حجم_API_جلب_طول": "binsize.lib.api.BinarySizeAPI.get_len",
    "بينسيز_ليب_ابي_بيناري_حجم_API_حمّل_بيانات": "binsize.lib.api.BinarySizeAPI.load_data",
    "بينسيز_ليب_ابي_بيناري_حجم_API_حمّل_كسف": "binsize.lib.api.BinarySizeAPI.load_csv",
    "بينسيز_ليب_ابي_بيناري_حجم_API_حمّل_ملف": "binsize.lib.api.BinarySizeAPI.load_file",
    "بينسيز_ليب_ابي_بيناري_حجم_API_رتّب": "binsize.lib.api.BinarySizeAPI.sort",
    "بينسيز_ليب_ابي_بيناري_حجم_API_شو": "binsize.lib.api.BinarySizeAPI.show",
    "بينسيز_ليب_ابي_بيناري_حجم_API_صفّي": "binsize.lib.api.BinarySizeAPI.filter",
    "بينسيز_ليب_ابي_رو_بيانات_لودير_API": "binsize.lib.api.RowDataLoaderAPI",
    "بينسيز_ليب_ابي_رو_بيانات_لودير_API_حمّل_بيانات_فروم_كسف": "binsize.lib.api.RowDataLoaderAPI.load_data_from_csv",
    "بينسيز_ليب_ابي_رو_بيانات_لودير_API_حمّل_بيانات_فروم_ملف": "binsize.lib.api.RowDataLoaderAPI.load_data_from_file",
    "بينسيز_ليب_ابي_رو_هاندلير_API": "binsize.lib.api.RowHandlerAPI",
    "بينسيز_ليب_ابي_رو_هاندلير_API_أضف_باسيك_معلومات": "binsize.lib.api.RowHandlerAPI.add_basic_info",
    "بينسيز_ليب_ابي_رو_هاندلير_API_أضف_ديفينيتيون": "binsize.lib.api.RowHandlerAPI.add_definition",
    "بينسيز_ليب_ابي_ساورك_ديفينيتيون_ذاكرة_مؤقتة_API": "binsize.lib.api.SourceDefinitionCacheAPI",
    "بينسيز_ليب_ابي_ساورك_ديفينيتيون_ذاكرة_مؤقتة_API_أضف": "binsize.lib.api.SourceDefinitionCacheAPI.add",
    "بينسيز_ليب_ابي_ساورك_ديفينيتيون_ذاكرة_مؤقتة_API_جلب": "binsize.lib.api.SourceDefinitionCacheAPI.get",
    "بينسيز_ليب_ابي_ساورك_ديفينيتيون_ذاكرة_مؤقتة_API_هل_ينفاليداتيد": "binsize.lib.api.SourceDefinitionCacheAPI.is_invalidated",
    "بينسيز_ليب_ابي_طبّق_ملف_ينكلودير_API": "binsize.lib.api.MapFileIncluderAPI",
    "بينسيز_ليب_ابي_طبّق_ملف_ينكلودير_API_أضف_معلومات": "binsize.lib.api.MapFileIncluderAPI.add_info",
    "بينسيز_ليب_بويلد_ديفينيتيون_لودير_بويلد_ديفينيتيون_لودير": "binsize.lib.build_definition_loader.BuildDefinitionLoader",
    "بينسيز_ليب_بويلد_ديفينيتيون_لودير_بويلد_ديفينيتيون_لودير_جلب": "binsize.lib.build_definition_loader.BuildDefinitionLoader.get",
    "بينسيز_ليب_بويلد_ديفينيتيون_لودير_بويلد_ديفينيتيون_لودير_حمّل": "binsize.lib.build_definition_loader.BuildDefinitionLoader.load",
    "بينسيز_ليب_بويلد_ديفينيتيون_لودير_جلب_نم_اوتبوت": "binsize.lib.build_definition_loader.get_nm_output",
    "بينسيز_ليب_بيانات_لودير_بلوتي_بيانات_لودير": "binsize.lib.data_loader.BloatyDataLoader",
    "بينسيز_ليب_بيانات_لودير_بلوتي_بيانات_لودير_جلب_كسف_اوتبوت": "binsize.lib.data_loader.BloatyDataLoader.get_csv_output",
    "بينسيز_ليب_بيانات_لودير_بلوتي_بيانات_لودير_حمّل_بيانات_فروم_كسف": "binsize.lib.data_loader.BloatyDataLoader.load_data_from_csv",
    "بينسيز_ليب_بيانات_لودير_بلوتي_بيانات_لودير_حمّل_بيانات_فروم_ملف": "binsize.lib.data_loader.BloatyDataLoader.load_data_from_file",
    "بينسيز_ليب_بيانات_لودير_بلوتي_رو": "binsize.lib.data_loader.BloatyRow",
    "بينسيز_ليب_بيانات_هاندلير_رو_هاندلير_فاكتوري": "binsize.lib.data_handler.RowHandlerFactory",
    "بينسيز_ليب_بيناري_حجم_اجريجات_روس": "binsize.lib.binary_size.aggregate_rows",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم": "binsize.lib.binary_size.BinarySize",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_أضف_باسيك_معلومات": "binsize.lib.binary_size.BinarySize.add_basic_info",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_أضف_ديفينيتيونس": "binsize.lib.binary_size.BinarySize.add_definitions",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_اجريجات": "binsize.lib.binary_size.BinarySize.aggregate",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_جلب": "binsize.lib.binary_size.BinarySize.get",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_جلب_حجم": "binsize.lib.binary_size.BinarySize.get_size",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_جلب_طول": "binsize.lib.binary_size.BinarySize.get_len",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_حمّل_بيانات": "binsize.lib.binary_size.BinarySize.load_data",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_حمّل_كسف": "binsize.lib.binary_size.BinarySize.load_csv",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_حمّل_ملف": "binsize.lib.binary_size.BinarySize.load_file",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_رتّب": "binsize.lib.binary_size.BinarySize.sort",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_شو": "binsize.lib.binary_size.BinarySize.show",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_صفّي": "binsize.lib.binary_size.BinarySize.filter",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_وس_طبّق_ملف": "binsize.lib.binary_size.BinarySize.use_map_file",
    "بينسيز_ليب_رو_هاندلير_روست_جلب_ريد_من_هيكس_سوفيكس": "binsize.lib.row_handler_rust.get_rid_of_hex_suffix",
    "بينسيز_ليب_رو_هاندلير_روست_جلب_ريل_سيمبول_فروم_الياس": "binsize.lib.row_handler_rust.get_real_symbol_from_alias",
    "بينسيز_ليب_رو_هاندلير_روست_جلب_سطر_نوم": "binsize.lib.row_handler_rust.get_line_num",
    "بينسيز_ليب_رو_هاندلير_روست_روست_رو": "binsize.lib.row_handler_rust.RustRow",
    "بينسيز_ليب_رو_هاندلير_روست_ريبلاك_دولار_ينكودينجس": "binsize.lib.row_handler_rust.replace_dollar_encodings",
    "بينسيز_ليب_رو_هاندلير_روست_ريسولف_تريزورليب_سيمبول": "binsize.lib.row_handler_rust.resolve_trezorlib_symbol",
    "بينسيز_ليب_رو_هاندلير_روست_صفّي_نونريليفانت_عناصر": "binsize.lib.row_handler_rust.filter_nonrelevant_items",
    "بينسيز_ليب_رو_هاندلير_ك_C_رو": "binsize.lib.row_handler_c.CRow",
    "بينسيز_ليب_رو_هاندلير_ك_جد_ديفينيتيون_ين_أسطر": "binsize.lib.row_handler_c.find_definition_in_lines",
    "بينسيز_ليب_رو_هاندلير_ك_جد_عند_ليست_سوميثينج": "binsize.lib.row_handler_c.find_at_least_something",
    "بينسيز_ليب_رو_هاندلير_ك_جلب_افتراضي_ديفينيتيون": "binsize.lib.row_handler_c.get_default_definition",
    "بينسيز_ليب_رو_هاندلير_ك_جلب_يكسيستينج_ديفينيتيون": "binsize.lib.row_handler_c.get_existing_definition",
    "بينسيز_ليب_رو_هاندلير_ك_فاليدات_سطر_فور_ديفينيتيون": "binsize.lib.row_handler_c.validate_line_for_definition",
    "بينسيز_ليب_رو_هاندلير_ك_كلين_سبيسيال_سيمبولس": "binsize.lib.row_handler_c.clean_special_symbols",
    "بينسيز_ليب_رو_هاندلير_كومون_كومون_رو": "binsize.lib.row_handler_common.CommonRow",
    "بينسيز_ليب_رو_هاندلير_كومون_كومون_رو_أضف_باسيك_معلومات": "binsize.lib.row_handler_common.CommonRow.add_basic_info",
    "بينسيز_ليب_رو_هاندلير_كومون_كومون_رو_أضف_ديفينيتيون": "binsize.lib.row_handler_common.CommonRow.add_definition",
    "بينسيز_ليب_رو_هاندلير_مبي_احذف_سترانج_سوفيكسيس": "binsize.lib.row_handler_mpy.remove_strange_suffixes",
    "بينسيز_ليب_رو_هاندلير_مبي_ريسولف_فونكتيون_اسم": "binsize.lib.row_handler_mpy.resolve_function_name",
    "بينسيز_ليب_رو_هاندلير_مبي_ميكروبيثون_رو": "binsize.lib.row_handler_mpy.MicropythonRow",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون": "binsize.lib.row_handler_mpy.ObjectDefinition",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_جلب_سطر_رقم": "binsize.lib.row_handler_mpy.ObjectDefinition.get_line_number",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_جلب_فونك": "binsize.lib.row_handler_mpy.ObjectDefinition.get_func",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_جلب_كلاس": "binsize.lib.row_handler_mpy.ObjectDefinition.get_class",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_ريسولف_سيمبول": "binsize.lib.row_handler_mpy.ObjectDefinition.resolve_symbol",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_فونك_ناميس": "binsize.lib.row_handler_mpy.ObjectDefinition.func_names",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_كلاس_ناميس": "binsize.lib.row_handler_mpy.ObjectDefinition.class_names",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_يملك_توب_ليفيل_فونك": "binsize.lib.row_handler_mpy.ObjectDefinition.has_top_level_func",
    "بينسيز_ليب_رو_هاندلير_مبي_وبجيكت_ديفينيتيون_يملك_توب_ليفيل_كلاس": "binsize.lib.row_handler_mpy.ObjectDefinition.has_top_level_class",
    "بينسيز_ليب_ساورك_ديفينيتيون_ذاكرة_مؤقتة_ساورك_ديفينيتيون": "binsize.lib.source_definition_cache.SourceDefinition",
    "بينسيز_ليب_ساورك_ديفينيتيون_ذاكرة_مؤقتة_ساورك_ديفينيتيون_ذاكرة_مؤقتة": "binsize.lib.source_definition_cache.SourceDefinitionCache",
    "بينسيز_ليب_ساورك_ديفينيتيون_ذاكرة_مؤقتة_ساورك_ديفينيتيون_ذاكرة_مؤقتة_أضف": "binsize.lib.source_definition_cache.SourceDefinitionCache.add",
    "بينسيز_ليب_ساورك_ديفينيتيون_ذاكرة_مؤقتة_ساورك_ديفينيتيون_ذاكرة_مؤقتة_جلب": "binsize.lib.source_definition_cache.SourceDefinitionCache.get",
    "بينسيز_ليب_ساورك_ديفينيتيون_ذاكرة_مؤقتة_ساورك_ديفينيتيون_ذاكرة_مؤقتة_هل_ينفاليداتيد": "binsize.lib.source_definition_cache.SourceDefinitionCache.is_invalidated",
    "بينسيز_ليب_طبّق_ملف_اناليزير_جلب_سيكتيون_بيانات": "binsize.lib.map_file_analyzer.get_section_data",
    "بينسيز_ليب_طبّق_ملف_اناليزير_سيكتيون_عنصر": "binsize.lib.map_file_analyzer.SectionItem",
    "بينسيز_ليب_طبّق_ملف_اناليزير_سيكتيون_عنصر_إجمالي_حجم": "binsize.lib.map_file_analyzer.SectionItem.total_size",
    "بينسيز_ليب_طبّق_ملف_اناليزير_شو_طبّق_ملف_تري": "binsize.lib.map_file_analyzer.show_map_file_tree",
    "بينسيز_ليب_طبّق_ملف_اناليزير_ينتري": "binsize.lib.map_file_analyzer.Entry",
    "بينسيز_ليب_طبّق_ملف_ينكلودير_أضف_طبّق_ملف_معلومات": "binsize.lib.map_file_includer.add_map_file_info",
    "بينسيز_ليب_طبّق_ملف_ينكلودير_جلب_سيمبول_سيزيس": "binsize.lib.map_file_includer.get_symbol_sizes",
    "بينسيز_ليب_طبّق_ملف_ينكلودير_جلب_سيمبولس_وي_ميس": "binsize.lib.map_file_includer.get_symbols_we_miss",
    "بينسيز_ليب_طبّق_ملف_ينكلودير_ديكريس_حجم_من_ميستيرياوس_سيكتيون": "binsize.lib.map_file_includer.decrease_size_of_mysterious_section",
    "بينسيز_ليب_طبّق_ملف_ينكلودير_طبّق_ملف_ينكلودير": "binsize.lib.map_file_includer.MapFileIncluder",
    "بينسيز_ليب_طبّق_ملف_ينكلودير_طبّق_ملف_ينكلودير_أضف_معلومات": "binsize.lib.map_file_includer.MapFileIncluder.add_info",
    "بينسيز_ليب_كومون_بروجريس_بار": "binsize.lib.common.ProgressBar",
    "بينسيز_ليب_كومون_بروجريس_بار_حدّث": "binsize.lib.common.ProgressBar.update",
    "بينسيز_ليب_كومون_ملف_ذاكرة_مؤقتة": "binsize.lib.common.file_cache",
    "بينسيز_وتيلس_جلب_سيكتيونس_سيزيس": "binsize.utils.get_sections_sizes",
    "بينسيز_وتيلس_شو_بيناريس_ديف": "binsize.utils.show_binaries_diff",
}

BINSIZE_CONSTS = {
    "بينسيز_بلوجينس_إحصاءات_TYPE_تشيكينج": "binsize.plugins.statistics.TYPE_CHECKING",
    "بينسيز_بلوجينس_حجم_تري_FILE_ماركير": "binsize.plugins.size_tree.FILE_MARKER",
    "بينسيز_بلوجينس_حجم_تري_TYPE_تشيكينج": "binsize.plugins.size_tree.TYPE_CHECKING",
    "بينسيز_سيتينجس_TYPE_تشيكينج": "binsize.settings.TYPE_CHECKING",
    "بينسيز_كلي_هيستوري_BUILD_CMD": "binsize.cli.history.BUILD_CMD",
    "بينسيز_كلي_هيستوري_ELF_FILE": "binsize.cli.history.ELF_FILE",
    "بينسيز_ليب_بويلد_ديفينيتيون_لودير_ROOT": "binsize.lib.build_definition_loader.ROOT",
    "بينسيز_ليب_بيانات_هاندلير_TYPE_تشيكينج": "binsize.lib.data_handler.TYPE_CHECKING",
    "بينسيز_ليب_بيناري_حجم_TYPE_تشيكينج": "binsize.lib.binary_size.TYPE_CHECKING",
    "بينسيز_ليب_بيناري_حجم_بيناري_حجم_NO_DATA_MSG": "binsize.lib.binary_size.BinarySize.NO_DATA_MSG",
    "بينسيز_ليب_رو_هاندلير_روست_TYPE_تشيكينج": "binsize.lib.row_handler_rust.TYPE_CHECKING",
    "بينسيز_ليب_رو_هاندلير_روست_ينفاليد_FILE_بريفيكس": "binsize.lib.row_handler_rust.INVALID_FILE_PREFIX",
    "بينسيز_ليب_رو_هاندلير_ك_ROOT": "binsize.lib.row_handler_c.ROOT",
    "بينسيز_ليب_رو_هاندلير_ك_TYPE_تشيكينج": "binsize.lib.row_handler_c.TYPE_CHECKING",
    "بينسيز_ليب_رو_هاندلير_كومون_TYPE_تشيكينج": "binsize.lib.row_handler_common.TYPE_CHECKING",
    "بينسيز_ليب_رو_هاندلير_كومون_ينفاليد_FILE_بريفيكس": "binsize.lib.row_handler_common.INVALID_FILE_PREFIX",
    "بينسيز_ليب_رو_هاندلير_مبي_TYPE_تشيكينج": "binsize.lib.row_handler_mpy.TYPE_CHECKING",
    "بينسيز_ليب_رو_هاندلير_مبي_ينفاليد_FILE_بريفيكس": "binsize.lib.row_handler_mpy.INVALID_FILE_PREFIX",
    "بينسيز_ليب_طبّق_ملف_اناليزير_TYPE_تشيكينج": "binsize.lib.map_file_analyzer.TYPE_CHECKING",
    "بينسيز_ليب_كومون_TYPE_تشيكينج": "binsize.lib.common.TYPE_CHECKING",
}

IMPORT_MODULES = ['binsize', 'binsize.cli.build', 'binsize.cli.commit', 'binsize.cli.history', 'binsize.lib.api', 'binsize.lib.binary_size', 'binsize.lib.build_definition_loader', 'binsize.lib.common', 'binsize.lib.data_handler', 'binsize.lib.data_loader', 'binsize.lib.map_file_analyzer', 'binsize.lib.map_file_includer', 'binsize.lib.row_handler_c', 'binsize.lib.row_handler_common', 'binsize.lib.row_handler_mpy', 'binsize.lib.row_handler_rust', 'binsize.lib.source_definition_cache', 'binsize.plugins.size_tree', 'binsize.plugins.statistics', 'binsize.settings', 'binsize.utils']
IMPORT_CHECK = r"(?<![\w.])(?:binsize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BINSIZE_HELP = [
    "# binsize - مكتبة binsize للغة APL",
]

_BINSIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _binsize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BINSIZE_CONSTS:
        return BINSIZE_CONSTS[word]
    if word in BINSIZE_FUNCS:
        return BINSIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BINSIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BINSIZE_TOKEN.sub(_binsize_replace, text)
