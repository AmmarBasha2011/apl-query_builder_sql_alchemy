"""مولّد تلقائياً — مكتبة query_builder_sql_alchemy لـ APL.

مكتبة QueryBuilderSqlAlchemy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية QueryBuilderSqlAlchemy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUERY_BUILDER_SQL_ALCHEMY_FUNCS = {
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_شرط": "QueryBuilderSqlAlchemy.query_builder.Condition",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_شرط_إلى_سقل_نص": "QueryBuilderSqlAlchemy.query_builder.Condition.to_sql_string",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_شرط_جمّع": "QueryBuilderSqlAlchemy.query_builder.ConditionGroup",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_شرط_جمّع_إلى_سقل_نص": "QueryBuilderSqlAlchemy.query_builder.ConditionGroup.to_sql_string",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_اربط": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.join",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_اند_جمّع": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.and_group",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_بويلد": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.build",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_بويلد_عدد_كويري": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.build_count_query",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_بيتوين": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.between",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_جريتير_ثان": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.greater_than",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_جريتير_ثان_ور_يكوال": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.greater_than_or_equal",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_حد": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.limit",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_ريسيت": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.reset",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_سيليكت": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.select",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_فروم_تابل": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.from_table",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_ليس_ثان": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.less_than",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_ليس_ثان_ور_يكوال": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.less_than_or_equal",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_ليك": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.like",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_نوت_يكوالس": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.not_equals",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_ور_جمّع": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.or_group",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_وردير_حسب": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.order_by",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_وفسيت": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.offset",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_وهير": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.where",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_يكوالس": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.equals",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_كويري_بويلدير_ين_قائمة": "QueryBuilderSqlAlchemy.query_builder.QueryBuilder.in_list",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور": "QueryBuilderSqlAlchemy.query_builder.Operator",
}

QUERY_BUILDER_SQL_ALCHEMY_CONSTS = {
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_EQ": "QueryBuilderSqlAlchemy.query_builder.Operator.EQ",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_GE": "QueryBuilderSqlAlchemy.query_builder.Operator.GE",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_GT": "QueryBuilderSqlAlchemy.query_builder.Operator.GT",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_IN": "QueryBuilderSqlAlchemy.query_builder.Operator.IN",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_LE": "QueryBuilderSqlAlchemy.query_builder.Operator.LE",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_LIKE": "QueryBuilderSqlAlchemy.query_builder.Operator.LIKE",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_LT": "QueryBuilderSqlAlchemy.query_builder.Operator.LT",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_NE": "QueryBuilderSqlAlchemy.query_builder.Operator.NE",
    "كويري_بويلدير_سقل_التشيمي_كويري_بويلدير_وبيراتور_بيتوين": "QueryBuilderSqlAlchemy.query_builder.Operator.BETWEEN",
}

IMPORT_MODULES = ['QueryBuilderSqlAlchemy', 'QueryBuilderSqlAlchemy.query_builder']
IMPORT_CHECK = r"(?<![\w.])(?:QueryBuilderSqlAlchemy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUERY_BUILDER_SQL_ALCHEMY_HELP = [
    "# query_builder_sql_alchemy - مكتبة QueryBuilderSqlAlchemy للغة APL",
]

_QUERY_BUILDER_SQL_ALCHEMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _query_builder_sql_alchemy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUERY_BUILDER_SQL_ALCHEMY_CONSTS:
        return QUERY_BUILDER_SQL_ALCHEMY_CONSTS[word]
    if word in QUERY_BUILDER_SQL_ALCHEMY_FUNCS:
        return QUERY_BUILDER_SQL_ALCHEMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUERY_BUILDER_SQL_ALCHEMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUERY_BUILDER_SQL_ALCHEMY_TOKEN.sub(_query_builder_sql_alchemy_replace, text)
