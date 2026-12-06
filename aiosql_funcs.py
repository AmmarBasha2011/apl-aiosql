"""مولّد تلقائياً — مكتبة aiosql لـ APL.

مكتبة aiosql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiosql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOSQL_FUNCS = {
    "يوسقل_أنواع_SQL_وبيراتيون_نوع": "aiosql.types.SQLOperationType",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول": "aiosql.types.AsyncDriverAdapterProtocol",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف": "aiosql.types.AsyncDriverAdapterProtocol.insert_update_delete",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف_كثير": "aiosql.types.AsyncDriverAdapterProtocol.insert_update_delete_many",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_أدرج_ريتورنينج": "aiosql.types.AsyncDriverAdapterProtocol.insert_returning",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_بروسيس_سقل": "aiosql.types.AsyncDriverAdapterProtocol.process_sql",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت": "aiosql.types.AsyncDriverAdapterProtocol.select",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت_قيمة": "aiosql.types.AsyncDriverAdapterProtocol.select_value",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت_كورسور": "aiosql.types.AsyncDriverAdapterProtocol.select_cursor",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت_واحد": "aiosql.types.AsyncDriverAdapterProtocol.select_one",
    "يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_يكسيكوت_سكريبت": "aiosql.types.AsyncDriverAdapterProtocol.execute_script",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول": "aiosql.types.SyncDriverAdapterProtocol",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف": "aiosql.types.SyncDriverAdapterProtocol.insert_update_delete",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف_كثير": "aiosql.types.SyncDriverAdapterProtocol.insert_update_delete_many",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_أدرج_ريتورنينج": "aiosql.types.SyncDriverAdapterProtocol.insert_returning",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_بروسيس_سقل": "aiosql.types.SyncDriverAdapterProtocol.process_sql",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت": "aiosql.types.SyncDriverAdapterProtocol.select",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت_قيمة": "aiosql.types.SyncDriverAdapterProtocol.select_value",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت_كورسور": "aiosql.types.SyncDriverAdapterProtocol.select_cursor",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت_واحد": "aiosql.types.SyncDriverAdapterProtocol.select_one",
    "يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_يكسيكوت_سكريبت": "aiosql.types.SyncDriverAdapterProtocol.execute_script",
    "يوسقل_أنواع_كويري_داتوم": "aiosql.types.QueryDatum",
    "يوسقل_أنواع_كويري_فن": "aiosql.types.QueryFn",
    "يوسقل_ادابتيرس_ابيفورمات_اسينك_بي_فورمات_ادابتير": "aiosql.adapters.apyformat.AsyncPyFormatAdapter",
    "يوسقل_ادابتيرس_ابيفورمات_اسينك_بي_فورمات_ادابتير_بروسيس_سقل": "aiosql.adapters.apyformat.AsyncPyFormatAdapter.process_sql",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير": "aiosql.adapters.ageneric.AsyncGenericAdapter",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_أدرج_حدّث_احذف": "aiosql.adapters.ageneric.AsyncGenericAdapter.insert_update_delete",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_أدرج_حدّث_احذف_كثير": "aiosql.adapters.ageneric.AsyncGenericAdapter.insert_update_delete_many",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.ageneric.AsyncGenericAdapter.insert_returning",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_بروسيس_سقل": "aiosql.adapters.ageneric.AsyncGenericAdapter.process_sql",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت": "aiosql.adapters.ageneric.AsyncGenericAdapter.select",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت_قيمة": "aiosql.adapters.ageneric.AsyncGenericAdapter.select_value",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت_كورسور": "aiosql.adapters.ageneric.AsyncGenericAdapter.select_cursor",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت_واحد": "aiosql.adapters.ageneric.AsyncGenericAdapter.select_one",
    "يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_يكسيكوت_سكريبت": "aiosql.adapters.ageneric.AsyncGenericAdapter.execute_script",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير": "aiosql.adapters.asyncpg.AsyncPGAdapter",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_أدرج_حدّث_احذف": "aiosql.adapters.asyncpg.AsyncPGAdapter.insert_update_delete",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_أدرج_حدّث_احذف_كثير": "aiosql.adapters.asyncpg.AsyncPGAdapter.insert_update_delete_many",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.asyncpg.AsyncPGAdapter.insert_returning",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_بروسيس_سقل": "aiosql.adapters.asyncpg.AsyncPGAdapter.process_sql",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت": "aiosql.adapters.asyncpg.AsyncPGAdapter.select",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت_قيمة": "aiosql.adapters.asyncpg.AsyncPGAdapter.select_value",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت_كورسور": "aiosql.adapters.asyncpg.AsyncPGAdapter.select_cursor",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت_واحد": "aiosql.adapters.asyncpg.AsyncPGAdapter.select_one",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_ميب_وردير_بارامس": "aiosql.adapters.asyncpg.AsyncPGAdapter.maybe_order_params",
    "يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_يكسيكوت_سكريبت": "aiosql.adapters.asyncpg.AsyncPGAdapter.execute_script",
    "يوسقل_ادابتيرس_اسينكبج_ميب_اكوير": "aiosql.adapters.asyncpg.MaybeAcquire",
    "يوسقل_ادابتيرس_بج_8000_بج_8000_ادابتير": "aiosql.adapters.pg8000.Pg8000Adapter",
    "يوسقل_ادابتيرس_بيفورمات_بي_فورمات_ادابتير": "aiosql.adapters.pyformat.PyFormatAdapter",
    "يوسقل_ادابتيرس_بيفورمات_بي_فورمات_ادابتير_بروسيس_سقل": "aiosql.adapters.pyformat.PyFormatAdapter.process_sql",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير": "aiosql.adapters.generic.GenericAdapter",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_أدرج_حدّث_احذف": "aiosql.adapters.generic.GenericAdapter.insert_update_delete",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_أدرج_حدّث_احذف_كثير": "aiosql.adapters.generic.GenericAdapter.insert_update_delete_many",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.generic.GenericAdapter.insert_returning",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_بروسيس_سقل": "aiosql.adapters.generic.GenericAdapter.process_sql",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت": "aiosql.adapters.generic.GenericAdapter.select",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت_قيمة": "aiosql.adapters.generic.GenericAdapter.select_value",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت_كورسور": "aiosql.adapters.generic.GenericAdapter.select_cursor",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت_واحد": "aiosql.adapters.generic.GenericAdapter.select_one",
    "يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_يكسيكوت_سكريبت": "aiosql.adapters.generic.GenericAdapter.execute_script",
    "يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير": "aiosql.adapters.duckdb.DuckDBAdapter",
    "يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.duckdb.DuckDBAdapter.insert_returning",
    "يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_بروسيس_سقل": "aiosql.adapters.duckdb.DuckDBAdapter.process_sql",
    "يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_سيليكت": "aiosql.adapters.duckdb.DuckDBAdapter.select",
    "يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_سيليكت_واحد": "aiosql.adapters.duckdb.DuckDBAdapter.select_one",
    "يوسقل_ادابتيرس_سقليت_3_SQ_ليت_3_ادابتير": "aiosql.adapters.sqlite3.SQLite3Adapter",
    "يوسقل_ادابتيرس_سقليت_3_SQ_ليت_3_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.sqlite3.SQLite3Adapter.insert_returning",
    "يوسقل_ادابتيرس_سقليت_3_SQ_ليت_3_ادابتير_يكسيكوت_سكريبت": "aiosql.adapters.sqlite3.SQLite3Adapter.execute_script",
    "يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير": "aiosql.adapters.mysql.BrokenMySQLAdapter",
    "يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_أدرج_حدّث_احذف": "aiosql.adapters.mysql.BrokenMySQLAdapter.insert_update_delete",
    "يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.mysql.BrokenMySQLAdapter.insert_returning",
    "يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_سيليكت": "aiosql.adapters.mysql.BrokenMySQLAdapter.select",
    "يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_سيليكت_قيمة": "aiosql.adapters.mysql.BrokenMySQLAdapter.select_value",
    "يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_سيليكت_واحد": "aiosql.adapters.mysql.BrokenMySQLAdapter.select_one",
    "يوسقل_ادابتيرس_يوبج_يو_بج_ادابتير": "aiosql.adapters.aiopg.AioPgAdapter",
    "يوسقل_ادابتيرس_يوبج_يو_بج_ادابتير_أدرج_حدّث_احذف_كثير": "aiosql.adapters.aiopg.AioPgAdapter.insert_update_delete_many",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير": "aiosql.adapters.aiosqlite.AioSQLiteAdapter",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_أدرج_حدّث_احذف": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.insert_update_delete",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_أدرج_حدّث_احذف_كثير": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.insert_update_delete_many",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_أدرج_ريتورنينج": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.insert_returning",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_بروسيس_سقل": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.process_sql",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.select",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت_قيمة": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.select_value",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت_كورسور": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.select_cursor",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت_واحد": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.select_one",
    "يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_يكسيكوت_سكريبت": "aiosql.adapters.aiosqlite.AioSQLiteAdapter.execute_script",
    "يوسقل_كويري_لودير_كويري_لودير": "aiosql.query_loader.QueryLoader",
    "يوسقل_كويري_لودير_كويري_لودير_حمّل_كويري_بيانات_فروم_دير_مسار": "aiosql.query_loader.QueryLoader.load_query_data_from_dir_path",
    "يوسقل_كويري_لودير_كويري_لودير_حمّل_كويري_بيانات_فروم_سقل": "aiosql.query_loader.QueryLoader.load_query_data_from_sql",
    "يوسقل_كويري_لودير_كويري_لودير_حمّل_كويري_بيانات_فروم_ملف": "aiosql.query_loader.QueryLoader.load_query_data_from_file",
    "يوسقل_كويريس_كويريس": "aiosql.queries.Queries",
    "يوسقل_كويريس_كويريس_أضف_تشيلد_كويريس": "aiosql.queries.Queries.add_child_queries",
    "يوسقل_كويريس_كويريس_أضف_كويري": "aiosql.queries.Queries.add_query",
    "يوسقل_كويريس_كويريس_أضف_كويريس": "aiosql.queries.Queries.add_queries",
    "يوسقل_كويريس_كويريس_حمّل_فروم_تري": "aiosql.queries.Queries.load_from_tree",
    "يوسقل_كويريس_كويريس_حمّل_فروم_قائمة": "aiosql.queries.Queries.load_from_list",
    "يوسقل_وتيلس_SQL_بارس_استثناء": "aiosql.utils.SQLParseException",
    "يوسقل_وتيلس_SQL_حمّل_استثناء": "aiosql.utils.SQLLoadException",
    "يوسقل_يوسقل_ريجيستير_ادابتير": "aiosql.aiosql.register_adapter",
    "يوسقل_يوسقل_فروم_مسار": "aiosql.aiosql.from_path",
    "يوسقل_يوسقل_فروم_نص": "aiosql.aiosql.from_str",
}

AIOSQL_CONSTS = {
}

IMPORT_MODULES = ['aiosql', 'aiosql.adapters.ageneric', 'aiosql.adapters.aiopg', 'aiosql.adapters.aiosqlite', 'aiosql.adapters.apyformat', 'aiosql.adapters.asyncpg', 'aiosql.adapters.duckdb', 'aiosql.adapters.generic', 'aiosql.adapters.mysql', 'aiosql.adapters.pg8000', 'aiosql.adapters.pyformat', 'aiosql.adapters.sqlite3', 'aiosql.aiosql', 'aiosql.queries', 'aiosql.query_loader', 'aiosql.types', 'aiosql.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiosql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOSQL_HELP = [
    "# aiosql - مكتبة aiosql للغة APL",
]

_AIOSQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiosql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOSQL_CONSTS:
        return AIOSQL_CONSTS[word]
    if word in AIOSQL_FUNCS:
        return AIOSQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOSQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOSQL_TOKEN.sub(_aiosql_replace, text)
