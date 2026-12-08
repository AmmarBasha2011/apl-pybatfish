"""مولّد تلقائياً — مكتبة pybatfish لـ APL.

مكتبة docs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYBATFISH_FUNCS = {
    "دوكس_جيندوكس_بارس_ارجس": "docs.gendocs.parse_args",
    "دوكس_جيندوكس_باليت_اسم_رتّب_مفتاح": "docs.gendocs.palette_name_sort_key",
    "دوكس_جيندوكس_جد_باليتيس": "docs.gendocs.find_palettes",
    "دوكس_جيندوكس_جين_يماجيس": "docs.gendocs.gen_images",
    "دوكس_جيندوكس_ريندير_دوك_باج": "docs.gendocs.render_doc_page",
    "دوكس_جيندوكس_مكدوكس": "docs.gendocs.mkdocs",
    "دوكس_جيندوكس_مين": "docs.gendocs.main",
    "دوكس_نب_جين_تيستس_تيست_سبيسيفيرس_مد_تيست_سبيسيفيرس_وب_إلى_تاريخ": "docs.nb_gen_tests.test_specifiers_md.test_specifiers_up_to_date",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_اكتب_نوتيبوك": "docs.nb_gen.gen_question_notebooks.write_notebook",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جلب_اسم_إلى_قكلاس": "docs.nb_gen.gen_question_notebooks.get_name_to_qclass",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جينيرات_كاتيجوري_توك": "docs.nb_gen.gen_question_notebooks.generate_category_toc",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جينيرات_كل_نوتيبوكس": "docs.nb_gen.gen_question_notebooks.generate_all_notebooks",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جينيرات_كود_فور_كويستيون": "docs.nb_gen.gen_question_notebooks.generate_code_for_question",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جينيرات_كود_فور_كويستيونس": "docs.nb_gen.gen_question_notebooks.generate_code_for_questions",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جينيرات_نتيجة_يكساميناتيون": "docs.nb_gen.gen_question_notebooks.generate_result_examination",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_جينيرات_نوتيبوك": "docs.nb_gen.gen_question_notebooks.generate_notebook",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_حمّل_كويستيونس_يامل": "docs.nb_gen.gen_question_notebooks.load_questions_yaml",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_ضبط_بانداس_سيتينجس": "docs.nb_gen.gen_question_notebooks.set_pandas_settings",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_كوليكت_سنابشوتس": "docs.nb_gen.gen_question_notebooks.collect_snapshots",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_مين": "docs.nb_gen.gen_question_notebooks.main",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_يكسيكوت_نوتيبوك": "docs.nb_gen.gen_question_notebooks.execute_notebook",
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_ينيت_سنابشوتس": "docs.nb_gen.gen_question_notebooks.init_snapshots",
    "دوكس_نب_جين_دوك_تابليس_جلب_اوتبوت_تابل_أسطر": "docs.nb_gen.doc_tables.get_output_table_lines",
    "دوكس_نب_جين_دوك_تابليس_جلب_ديسك_اند_بارامس": "docs.nb_gen.doc_tables.get_desc_and_params",
    "دوكس_نب_جين_دوك_تابليس_جلب_ينبوت_تابل_أسطر": "docs.nb_gen.doc_tables.get_input_table_lines",
    "دوكس_نب_جين_دوك_تابليس_جين_اوتبوت_تابل": "docs.nb_gen.doc_tables.gen_output_table",
    "دوكس_نب_جين_دوك_تابليس_جين_ينبوت_تابل": "docs.nb_gen.doc_tables.gen_input_table",
    "دوكس_نب_جين_ستشيما_كونفيرت_ستشيما": "docs.nb_gen.schema.convert_schema",
}

PYBATFISH_CONSTS = {
    "دوكس_نب_جين_جين_كويستيون_نوتيبوكس_نيتورك_NAME": "docs.nb_gen.gen_question_notebooks.NETWORK_NAME",
}

IMPORT_MODULES = ['docs', 'docs.gendocs', 'docs.nb_gen.doc_tables', 'docs.nb_gen.gen_question_notebooks', 'docs.nb_gen.schema', 'docs.nb_gen_tests.test_specifiers_md']
IMPORT_CHECK = r"(?<![\w.])(?:docs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYBATFISH_HELP = [
    "# pybatfish - مكتبة docs للغة APL",
]

_PYBATFISH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pybatfish_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYBATFISH_CONSTS:
        return PYBATFISH_CONSTS[word]
    if word in PYBATFISH_FUNCS:
        return PYBATFISH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYBATFISH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYBATFISH_TOKEN.sub(_pybatfish_replace, text)
