"""مولّد تلقائياً — مكتبة mecab لـ APL.

مكتبة MeCab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية MeCab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MECAB_FUNCS = {
    "مي_كاب_تاجير": "MeCab.Tagger",
    "مي_كاب_تاجير_التالي": "MeCab.Tagger.next",
    "مي_كاب_تاجير_التالي_نود": "MeCab.Tagger.nextNode",
    "مي_كاب_تاجير_بارتيال": "MeCab.Tagger.partial",
    "مي_كاب_تاجير_بارس": "MeCab.Tagger.parse",
    "مي_كاب_تاجير_بارس_N_بيست": "MeCab.Tagger.parseNBest",
    "مي_كاب_تاجير_بارس_N_بيست_ينيت": "MeCab.Tagger.parseNBestInit",
    "مي_كاب_تاجير_بارس_إلى_نص": "MeCab.Tagger.parseToString",
    "مي_كاب_تاجير_بارس_إلى_نود": "MeCab.Tagger.parseToNode",
    "مي_كاب_تاجير_ثيتا": "MeCab.Tagger.theta",
    "مي_كاب_تاجير_ديكتيوناري_معلومات": "MeCab.Tagger.dictionary_info",
    "مي_كاب_تاجير_ريكويست_نوع": "MeCab.Tagger.request_type",
    "مي_كاب_تاجير_ضبط_بارتيال": "MeCab.Tagger.set_partial",
    "مي_كاب_تاجير_ضبط_ثيتا": "MeCab.Tagger.set_theta",
    "مي_كاب_تاجير_ضبط_ريكويست_نوع": "MeCab.Tagger.set_request_type",
    "مي_كاب_تاجير_ضبط_كل_مورفس": "MeCab.Tagger.set_all_morphs",
    "مي_كاب_تاجير_ضبط_لاتيك_ليفيل": "MeCab.Tagger.set_lattice_level",
    "مي_كاب_تاجير_فورمات_نود": "MeCab.Tagger.formatNode",
    "مي_كاب_تاجير_فيرسيون": "MeCab.Tagger.version",
    "مي_كاب_تاجير_كل_مورفس": "MeCab.Tagger.all_morphs",
    "مي_كاب_تاجير_لاتيك_ليفيل": "MeCab.Tagger.lattice_level",
    "مي_كاب_تاجير_وهات": "MeCab.Tagger.what",
    "مي_كاب_ديكتيوناري_معلومات": "MeCab.DictionaryInfo",
    "مي_كاب_لاتيك": "MeCab.Lattice",
    "مي_كاب_لاتيك_Z": "MeCab.Lattice.Z",
    "مي_كاب_لاتيك_أضف_ريكويست_نوع": "MeCab.Lattice.add_request_type",
    "مي_كاب_لاتيك_إلى_نص": "MeCab.Lattice.toString",
    "مي_كاب_لاتيك_احذف_ريكويست_نوع": "MeCab.Lattice.remove_request_type",
    "مي_كاب_لاتيك_التالي": "MeCab.Lattice.next",
    "مي_كاب_لاتيك_امسح": "MeCab.Lattice.clear",
    "مي_كاب_لاتيك_باونداري_كونسترينت": "MeCab.Lattice.boundary_constraint",
    "مي_كاب_لاتيك_بداية_نوديس": "MeCab.Lattice.begin_nodes",
    "مي_كاب_لاتيك_بوس_نود": "MeCab.Lattice.bos_node",
    "مي_كاب_لاتيك_ثيتا": "MeCab.Lattice.theta",
    "مي_كاب_لاتيك_جديد_نود": "MeCab.Lattice.newNode",
    "مي_كاب_لاتيك_حجم": "MeCab.Lattice.size",
    "مي_كاب_لاتيك_ريكويست_نوع": "MeCab.Lattice.request_type",
    "مي_كاب_لاتيك_سينتينك": "MeCab.Lattice.sentence",
    "مي_كاب_لاتيك_ضبط_Z": "MeCab.Lattice.set_Z",
    "مي_كاب_لاتيك_ضبط_باونداري_كونسترينت": "MeCab.Lattice.set_boundary_constraint",
    "مي_كاب_لاتيك_ضبط_ثيتا": "MeCab.Lattice.set_theta",
    "مي_كاب_لاتيك_ضبط_ريكويست_نوع": "MeCab.Lattice.set_request_type",
    "مي_كاب_لاتيك_ضبط_سينتينك": "MeCab.Lattice.set_sentence",
    "مي_كاب_لاتيك_ضبط_فيتور_كونسترينت": "MeCab.Lattice.set_feature_constraint",
    "مي_كاب_لاتيك_ضبط_نتيجة": "MeCab.Lattice.set_result",
    "مي_كاب_لاتيك_ضبط_وهات": "MeCab.Lattice.set_what",
    "مي_كاب_لاتيك_فيتور_كونسترينت": "MeCab.Lattice.feature_constraint",
    "مي_كاب_لاتيك_نهاية_نوديس": "MeCab.Lattice.end_nodes",
    "مي_كاب_لاتيك_هل_افيلابل": "MeCab.Lattice.is_available",
    "مي_كاب_لاتيك_وهات": "MeCab.Lattice.what",
    "مي_كاب_لاتيك_يملك_ريكويست_نوع": "MeCab.Lattice.has_request_type",
    "مي_كاب_لاتيك_يملك_كونسترينت": "MeCab.Lattice.has_constraint",
    "مي_كاب_لاتيك_ينوم_N_بيست_اس_نص": "MeCab.Lattice.enumNBestAsString",
    "مي_كاب_لاتيك_يوس_نود": "MeCab.Lattice.eos_node",
    "مي_كاب_مسار": "MeCab.Path",
    "مي_كاب_موديل": "MeCab.Model",
    "مي_كاب_موديل_إنشاء_تاجير": "MeCab.Model.createTagger",
    "مي_كاب_موديل_إنشاء_لاتيك": "MeCab.Model.createLattice",
    "مي_كاب_موديل_ترانسيتيون_كوست": "MeCab.Model.transition_cost",
    "مي_كاب_موديل_ديكتيوناري_معلومات": "MeCab.Model.dictionary_info",
    "مي_كاب_موديل_سواب": "MeCab.Model.swap",
    "مي_كاب_موديل_فيرسيون": "MeCab.Model.version",
    "مي_كاب_موديل_لوكوب": "MeCab.Model.lookup",
    "مي_كاب_نود": "MeCab.Node",
}

MECAB_CONSTS = {
    "مي_كاب_MECAB_ALL_مورفس": "MeCab.MECAB_ALL_MORPHS",
    "مي_كاب_MECAB_ANY_باونداري": "MeCab.MECAB_ANY_BOUNDARY",
    "مي_كاب_MECAB_BOS_NODE": "MeCab.MECAB_BOS_NODE",
    "مي_كاب_MECAB_EON_NODE": "MeCab.MECAB_EON_NODE",
    "مي_كاب_MECAB_EOS_NODE": "MeCab.MECAB_EOS_NODE",
    "مي_كاب_MECAB_NBEST": "MeCab.MECAB_NBEST",
    "مي_كاب_MECAB_NOR_NODE": "MeCab.MECAB_NOR_NODE",
    "مي_كاب_MECAB_ONE_BEST": "MeCab.MECAB_ONE_BEST",
    "مي_كاب_MECAB_SYS_DIC": "MeCab.MECAB_SYS_DIC",
    "مي_كاب_MECAB_TOKEN_باونداري": "MeCab.MECAB_TOKEN_BOUNDARY",
    "مي_كاب_MECAB_UNK_DIC": "MeCab.MECAB_UNK_DIC",
    "مي_كاب_MECAB_UNK_NODE": "MeCab.MECAB_UNK_NODE",
    "مي_كاب_MECAB_USR_DIC": "MeCab.MECAB_USR_DIC",
    "مي_كاب_MECAB_التيرناتيف": "MeCab.MECAB_ALTERNATIVE",
    "مي_كاب_MECAB_الوكات_سينتينك": "MeCab.MECAB_ALLOCATE_SENTENCE",
    "مي_كاب_MECAB_بارتيال": "MeCab.MECAB_PARTIAL",
    "مي_كاب_MECAB_مارجينال_PROB": "MeCab.MECAB_MARGINAL_PROB",
    "مي_كاب_MECAB_ينسيد_TOKEN": "MeCab.MECAB_INSIDE_TOKEN",
    "مي_كاب_فيرسيون": "MeCab.VERSION",
}

IMPORT_MODULES = ['MeCab']
IMPORT_CHECK = r"(?<![\w.])(?:MeCab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MECAB_HELP = [
    "# mecab - مكتبة MeCab للغة APL",
]

_MECAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mecab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MECAB_CONSTS:
        return MECAB_CONSTS[word]
    if word in MECAB_FUNCS:
        return MECAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MECAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MECAB_TOKEN.sub(_mecab_replace, text)
