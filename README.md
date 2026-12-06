# مكتبة aiosql للغة APL

مكتبة aiosql للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiosql`.

## التثبيت

```
عمار مكتبة تحميل aiosql
```

أو من داخل مشروعك:

```apl
استورد aiosql
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiosql`، فلازم تكون متسطبة:

```
pip install aiosql
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 101، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوسقل_أنواع_SQL_وبيراتيون_نوع` | `aiosql.types.SQLOperationType` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول` | `aiosql.types.AsyncDriverAdapterProtocol` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف` | `aiosql.types.AsyncDriverAdapterProtocol.insert_update_delete` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف_كثير` | `aiosql.types.AsyncDriverAdapterProtocol.insert_update_delete_many` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_أدرج_ريتورنينج` | `aiosql.types.AsyncDriverAdapterProtocol.insert_returning` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_بروسيس_سقل` | `aiosql.types.AsyncDriverAdapterProtocol.process_sql` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت` | `aiosql.types.AsyncDriverAdapterProtocol.select` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت_قيمة` | `aiosql.types.AsyncDriverAdapterProtocol.select_value` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت_كورسور` | `aiosql.types.AsyncDriverAdapterProtocol.select_cursor` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_سيليكت_واحد` | `aiosql.types.AsyncDriverAdapterProtocol.select_one` | دالة |
| `يوسقل_أنواع_اسينك_دريفير_ادابتير_بروتوكول_يكسيكوت_سكريبت` | `aiosql.types.AsyncDriverAdapterProtocol.execute_script` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول` | `aiosql.types.SyncDriverAdapterProtocol` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف` | `aiosql.types.SyncDriverAdapterProtocol.insert_update_delete` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_أدرج_حدّث_احذف_كثير` | `aiosql.types.SyncDriverAdapterProtocol.insert_update_delete_many` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_أدرج_ريتورنينج` | `aiosql.types.SyncDriverAdapterProtocol.insert_returning` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_بروسيس_سقل` | `aiosql.types.SyncDriverAdapterProtocol.process_sql` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت` | `aiosql.types.SyncDriverAdapterProtocol.select` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت_قيمة` | `aiosql.types.SyncDriverAdapterProtocol.select_value` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت_كورسور` | `aiosql.types.SyncDriverAdapterProtocol.select_cursor` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_سيليكت_واحد` | `aiosql.types.SyncDriverAdapterProtocol.select_one` | دالة |
| `يوسقل_أنواع_تزامن_دريفير_ادابتير_بروتوكول_يكسيكوت_سكريبت` | `aiosql.types.SyncDriverAdapterProtocol.execute_script` | دالة |
| `يوسقل_أنواع_كويري_داتوم` | `aiosql.types.QueryDatum` | دالة |
| `يوسقل_أنواع_كويري_فن` | `aiosql.types.QueryFn` | دالة |
| `يوسقل_ادابتيرس_ابيفورمات_اسينك_بي_فورمات_ادابتير` | `aiosql.adapters.apyformat.AsyncPyFormatAdapter` | دالة |
| `يوسقل_ادابتيرس_ابيفورمات_اسينك_بي_فورمات_ادابتير_بروسيس_سقل` | `aiosql.adapters.apyformat.AsyncPyFormatAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير` | `aiosql.adapters.ageneric.AsyncGenericAdapter` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_أدرج_حدّث_احذف` | `aiosql.adapters.ageneric.AsyncGenericAdapter.insert_update_delete` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_أدرج_حدّث_احذف_كثير` | `aiosql.adapters.ageneric.AsyncGenericAdapter.insert_update_delete_many` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.ageneric.AsyncGenericAdapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_بروسيس_سقل` | `aiosql.adapters.ageneric.AsyncGenericAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت` | `aiosql.adapters.ageneric.AsyncGenericAdapter.select` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت_قيمة` | `aiosql.adapters.ageneric.AsyncGenericAdapter.select_value` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت_كورسور` | `aiosql.adapters.ageneric.AsyncGenericAdapter.select_cursor` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_سيليكت_واحد` | `aiosql.adapters.ageneric.AsyncGenericAdapter.select_one` | دالة |
| `يوسقل_ادابتيرس_اجينيريك_اسينك_جينيريك_ادابتير_يكسيكوت_سكريبت` | `aiosql.adapters.ageneric.AsyncGenericAdapter.execute_script` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير` | `aiosql.adapters.asyncpg.AsyncPGAdapter` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_أدرج_حدّث_احذف` | `aiosql.adapters.asyncpg.AsyncPGAdapter.insert_update_delete` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_أدرج_حدّث_احذف_كثير` | `aiosql.adapters.asyncpg.AsyncPGAdapter.insert_update_delete_many` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.asyncpg.AsyncPGAdapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_بروسيس_سقل` | `aiosql.adapters.asyncpg.AsyncPGAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت` | `aiosql.adapters.asyncpg.AsyncPGAdapter.select` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت_قيمة` | `aiosql.adapters.asyncpg.AsyncPGAdapter.select_value` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت_كورسور` | `aiosql.adapters.asyncpg.AsyncPGAdapter.select_cursor` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_سيليكت_واحد` | `aiosql.adapters.asyncpg.AsyncPGAdapter.select_one` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_ميب_وردير_بارامس` | `aiosql.adapters.asyncpg.AsyncPGAdapter.maybe_order_params` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_اسينك_PG_ادابتير_يكسيكوت_سكريبت` | `aiosql.adapters.asyncpg.AsyncPGAdapter.execute_script` | دالة |
| `يوسقل_ادابتيرس_اسينكبج_ميب_اكوير` | `aiosql.adapters.asyncpg.MaybeAcquire` | دالة |
| `يوسقل_ادابتيرس_بج_8000_بج_8000_ادابتير` | `aiosql.adapters.pg8000.Pg8000Adapter` | دالة |
| `يوسقل_ادابتيرس_بيفورمات_بي_فورمات_ادابتير` | `aiosql.adapters.pyformat.PyFormatAdapter` | دالة |
| `يوسقل_ادابتيرس_بيفورمات_بي_فورمات_ادابتير_بروسيس_سقل` | `aiosql.adapters.pyformat.PyFormatAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير` | `aiosql.adapters.generic.GenericAdapter` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_أدرج_حدّث_احذف` | `aiosql.adapters.generic.GenericAdapter.insert_update_delete` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_أدرج_حدّث_احذف_كثير` | `aiosql.adapters.generic.GenericAdapter.insert_update_delete_many` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.generic.GenericAdapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_بروسيس_سقل` | `aiosql.adapters.generic.GenericAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت` | `aiosql.adapters.generic.GenericAdapter.select` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت_قيمة` | `aiosql.adapters.generic.GenericAdapter.select_value` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت_كورسور` | `aiosql.adapters.generic.GenericAdapter.select_cursor` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_سيليكت_واحد` | `aiosql.adapters.generic.GenericAdapter.select_one` | دالة |
| `يوسقل_ادابتيرس_جينيريك_جينيريك_ادابتير_يكسيكوت_سكريبت` | `aiosql.adapters.generic.GenericAdapter.execute_script` | دالة |
| `يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير` | `aiosql.adapters.duckdb.DuckDBAdapter` | دالة |
| `يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.duckdb.DuckDBAdapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_بروسيس_سقل` | `aiosql.adapters.duckdb.DuckDBAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_سيليكت` | `aiosql.adapters.duckdb.DuckDBAdapter.select` | دالة |
| `يوسقل_ادابتيرس_دوكدب_دوك_DB_ادابتير_سيليكت_واحد` | `aiosql.adapters.duckdb.DuckDBAdapter.select_one` | دالة |
| `يوسقل_ادابتيرس_سقليت_3_SQ_ليت_3_ادابتير` | `aiosql.adapters.sqlite3.SQLite3Adapter` | دالة |
| `يوسقل_ادابتيرس_سقليت_3_SQ_ليت_3_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.sqlite3.SQLite3Adapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_سقليت_3_SQ_ليت_3_ادابتير_يكسيكوت_سكريبت` | `aiosql.adapters.sqlite3.SQLite3Adapter.execute_script` | دالة |
| `يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير` | `aiosql.adapters.mysql.BrokenMySQLAdapter` | دالة |
| `يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_أدرج_حدّث_احذف` | `aiosql.adapters.mysql.BrokenMySQLAdapter.insert_update_delete` | دالة |
| `يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.mysql.BrokenMySQLAdapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_سيليكت` | `aiosql.adapters.mysql.BrokenMySQLAdapter.select` | دالة |
| `يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_سيليكت_قيمة` | `aiosql.adapters.mysql.BrokenMySQLAdapter.select_value` | دالة |
| `يوسقل_ادابتيرس_ميسقل_بروكين_مي_SQL_ادابتير_سيليكت_واحد` | `aiosql.adapters.mysql.BrokenMySQLAdapter.select_one` | دالة |
| `يوسقل_ادابتيرس_يوبج_يو_بج_ادابتير` | `aiosql.adapters.aiopg.AioPgAdapter` | دالة |
| `يوسقل_ادابتيرس_يوبج_يو_بج_ادابتير_أدرج_حدّث_احذف_كثير` | `aiosql.adapters.aiopg.AioPgAdapter.insert_update_delete_many` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_أدرج_حدّث_احذف` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.insert_update_delete` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_أدرج_حدّث_احذف_كثير` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.insert_update_delete_many` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_أدرج_ريتورنينج` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.insert_returning` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_بروسيس_سقل` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.process_sql` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.select` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت_قيمة` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.select_value` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت_كورسور` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.select_cursor` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_سيليكت_واحد` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.select_one` | دالة |
| `يوسقل_ادابتيرس_يوسقليت_يو_SQ_ليت_ادابتير_يكسيكوت_سكريبت` | `aiosql.adapters.aiosqlite.AioSQLiteAdapter.execute_script` | دالة |
| `يوسقل_كويري_لودير_كويري_لودير` | `aiosql.query_loader.QueryLoader` | دالة |
| `يوسقل_كويري_لودير_كويري_لودير_حمّل_كويري_بيانات_فروم_دير_مسار` | `aiosql.query_loader.QueryLoader.load_query_data_from_dir_path` | دالة |
| `يوسقل_كويري_لودير_كويري_لودير_حمّل_كويري_بيانات_فروم_سقل` | `aiosql.query_loader.QueryLoader.load_query_data_from_sql` | دالة |
| `يوسقل_كويري_لودير_كويري_لودير_حمّل_كويري_بيانات_فروم_ملف` | `aiosql.query_loader.QueryLoader.load_query_data_from_file` | دالة |
| `يوسقل_كويريس_كويريس` | `aiosql.queries.Queries` | دالة |
| `يوسقل_كويريس_كويريس_أضف_تشيلد_كويريس` | `aiosql.queries.Queries.add_child_queries` | دالة |
| `يوسقل_كويريس_كويريس_أضف_كويري` | `aiosql.queries.Queries.add_query` | دالة |
| `يوسقل_كويريس_كويريس_أضف_كويريس` | `aiosql.queries.Queries.add_queries` | دالة |
| `يوسقل_كويريس_كويريس_حمّل_فروم_تري` | `aiosql.queries.Queries.load_from_tree` | دالة |
| `يوسقل_كويريس_كويريس_حمّل_فروم_قائمة` | `aiosql.queries.Queries.load_from_list` | دالة |
| `يوسقل_وتيلس_SQL_بارس_استثناء` | `aiosql.utils.SQLParseException` | دالة |
| `يوسقل_وتيلس_SQL_حمّل_استثناء` | `aiosql.utils.SQLLoadException` | دالة |
| `يوسقل_يوسقل_ريجيستير_ادابتير` | `aiosql.aiosql.register_adapter` | دالة |
| `يوسقل_يوسقل_فروم_مسار` | `aiosql.aiosql.from_path` | دالة |
| `يوسقل_يوسقل_فروم_نص` | `aiosql.aiosql.from_str` | دالة |
