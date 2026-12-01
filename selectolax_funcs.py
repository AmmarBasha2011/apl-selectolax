"""مولّد تلقائياً — مكتبة selectolax لـ APL.

محلل HTML سريع.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية selectolax، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SELECTOLAX_FUNCS = {
    "سيليكتولاكس_ليكسبور_سيليكتولاكس_خطأ": "selectolax.lexbor.SelectolaxError",
    "سيليكتولاكس_ليكسبور_ليكسبور_CSS_سيليكتور": "selectolax.lexbor.LexborCSSSelector",
    "سيليكتولاكس_ليكسبور_ليكسبور_CSS_سيليكتور_أي_مطابقات": "selectolax.lexbor.LexborCSSSelector.any_matches",
    "سيليكتولاكس_ليكسبور_ليكسبور_CSS_سيليكتور_جد": "selectolax.lexbor.LexborCSSSelector.find",
    "سيليكتولاكس_ليكسبور_ليكسبور_CSS_سيليكتور_جد_أول": "selectolax.lexbor.LexborCSSSelector.find_first",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير": "selectolax.lexbor.LexborHTMLParser",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_أي_كس_مطابقات": "selectolax.lexbor.LexborHTMLParser.any_css_matches",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_إنشاء_نود": "selectolax.lexbor.LexborHTMLParser.create_node",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_تاجس": "selectolax.lexbor.LexborHTMLParser.tags",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_تيمبلات_فراجمينتس": "selectolax.lexbor.LexborHTMLParser.template_fragments",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_ستريب_تاجس": "selectolax.lexbor.LexborHTMLParser.strip_tags",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_سكريبت_سركس_يحتوي": "selectolax.lexbor.LexborHTMLParser.script_srcs_contain",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_سكريبتس_يحتوي": "selectolax.lexbor.LexborHTMLParser.scripts_contain",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_سيليكت": "selectolax.lexbor.LexborHTMLParser.select",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_كس": "selectolax.lexbor.LexborHTMLParser.css",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_كس_أول": "selectolax.lexbor.LexborHTMLParser.css_first",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_كس_مطابقات": "selectolax.lexbor.LexborHTMLParser.css_matches",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_كلون": "selectolax.lexbor.LexborHTMLParser.clone",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_ميرج_نص_نوديس": "selectolax.lexbor.LexborHTMLParser.merge_text_nodes",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_نص": "selectolax.lexbor.LexborHTMLParser.text",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_هتمل_بريتي": "selectolax.lexbor.LexborHTMLParser.html_pretty",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_ونوراب_تاجس": "selectolax.lexbor.LexborHTMLParser.unwrap_tags",
    "سيليكتولاكس_ليكسبور_ليكسبور_HTML_بارسير_ينير_هتمل_بريتي": "selectolax.lexbor.LexborHTMLParser.inner_html_pretty",
    "سيليكتولاكس_ليكسبور_ليكسبور_اتريبوتيس": "selectolax.lexbor.LexborAttributes",
    "سيليكتولاكس_ليكسبور_ليكسبور_اتريبوتيس_جلب": "selectolax.lexbor.LexborAttributes.get",
    "سيليكتولاكس_ليكسبور_ليكسبور_اتريبوتيس_سجيت": "selectolax.lexbor.LexborAttributes.sget",
    "سيليكتولاكس_ليكسبور_ليكسبور_اتريبوتيس_عناصر": "selectolax.lexbor.LexborAttributes.items",
    "سيليكتولاكس_ليكسبور_ليكسبور_اتريبوتيس_قيم": "selectolax.lexbor.LexborAttributes.values",
    "سيليكتولاكس_ليكسبور_ليكسبور_اتريبوتيس_مفاتيح": "selectolax.lexbor.LexborAttributes.keys",
    "سيليكتولاكس_ليكسبور_ليكسبور_دوكومينت_خيارات": "selectolax.lexbor.LexborDocumentOptions",
    "سيليكتولاكس_ليكسبور_ليكسبور_سيليكتور": "selectolax.lexbor.LexborSelector",
    "سيليكتولاكس_ليكسبور_ليكسبور_سيليكتور_أي_اتريبوت_لونجير_ثان": "selectolax.lexbor.LexborSelector.any_attribute_longer_than",
    "سيليكتولاكس_ليكسبور_ليكسبور_سيليكتور_أي_نص_يحتوي": "selectolax.lexbor.LexborSelector.any_text_contains",
    "سيليكتولاكس_ليكسبور_ليكسبور_سيليكتور_اتريبوت_لونجير_ثان": "selectolax.lexbor.LexborSelector.attribute_longer_than",
    "سيليكتولاكس_ليكسبور_ليكسبور_سيليكتور_كس": "selectolax.lexbor.LexborSelector.css",
    "سيليكتولاكس_ليكسبور_ليكسبور_سيليكتور_نص_يحتوي": "selectolax.lexbor.LexborSelector.text_contains",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود": "selectolax.lexbor.LexborNode",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_أدرج_بعد": "selectolax.lexbor.LexborNode.insert_after",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_أدرج_تشيلد": "selectolax.lexbor.LexborNode.insert_child",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_أدرج_قبل": "selectolax.lexbor.LexborNode.insert_before",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_أي_كس_مطابقات": "selectolax.lexbor.LexborNode.any_css_matches",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_احذف": "selectolax.lexbor.LexborNode.remove",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ترافيرس": "selectolax.lexbor.LexborNode.traverse",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_تكرار": "selectolax.lexbor.LexborNode.iter",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_تيمبلات_فراجمينتس": "selectolax.lexbor.LexborNode.template_fragments",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ديكومبوس": "selectolax.lexbor.LexborNode.decompose",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ريبلاك_ويث": "selectolax.lexbor.LexborNode.replace_with",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ستريب_تاجس": "selectolax.lexbor.LexborNode.strip_tags",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_سكريبت_سركس_يحتوي": "selectolax.lexbor.LexborNode.script_srcs_contain",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_سكريبتس_يحتوي": "selectolax.lexbor.LexborNode.scripts_contain",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_سيليكت": "selectolax.lexbor.LexborNode.select",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_كس": "selectolax.lexbor.LexborNode.css",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_كس_أول": "selectolax.lexbor.LexborNode.css_first",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_كس_مطابقات": "selectolax.lexbor.LexborNode.css_matches",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_كلون": "selectolax.lexbor.LexborNode.clone",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ميرج_نص_نوديس": "selectolax.lexbor.LexborNode.merge_text_nodes",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_نص": "selectolax.lexbor.LexborNode.text",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_نص_ليكسبور": "selectolax.lexbor.LexborNode.text_lexbor",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_هتمل_بريتي": "selectolax.lexbor.LexborNode.html_pretty",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ونوراب": "selectolax.lexbor.LexborNode.unwrap",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ونوراب_تاجس": "selectolax.lexbor.LexborNode.unwrap_tags",
    "سيليكتولاكس_ليكسبور_ليكسبور_نود_ينير_هتمل_بريتي": "selectolax.lexbor.LexborNode.inner_html_pretty",
}

SELECTOLAX_CONSTS = {
    "سيليكتولاكس_ليكسبور_MAX_HTML_INPUT_SIZE": "selectolax.lexbor.MAX_HTML_INPUT_SIZE",
    "سيليكتولاكس_ليكسبور_ليكسبور_دوكومينت_خيارات_UNDEF": "selectolax.lexbor.LexborDocumentOptions.UNDEF",
    "سيليكتولاكس_ليكسبور_ليكسبور_دوكومينت_خيارات_WO_يفينتس": "selectolax.lexbor.LexborDocumentOptions.WO_EVENTS",
    "سيليكتولاكس_ليكسبور_ليكسبور_فيرسيون_MAJOR": "selectolax.lexbor.LEXBOR_VERSION_MAJOR",
    "سيليكتولاكس_ليكسبور_ليكسبور_فيرسيون_MINOR": "selectolax.lexbor.LEXBOR_VERSION_MINOR",
}

IMPORT_MODULES = ['selectolax', 'selectolax.lexbor']
IMPORT_CHECK = r"(?<![\w.])(?:selectolax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SELECTOLAX_HELP = [
    "# selectolax - محلل HTML سريع",
]

_SELECTOLAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _selectolax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SELECTOLAX_CONSTS:
        return SELECTOLAX_CONSTS[word]
    if word in SELECTOLAX_FUNCS:
        return SELECTOLAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SELECTOLAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SELECTOLAX_TOKEN.sub(_selectolax_replace, text)
