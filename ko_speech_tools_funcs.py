"""مولّد تلقائياً — مكتبة ko_speech_tools لـ APL.

مكتبة ko_speech_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ko_speech_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KO_SPEECH_TOOLS_FUNCS = {
    "كو_سبيتش_تولس_ج_2_ب_ج_2_ب_G_2_ب": "ko_speech_tools.g2p.g2p.G2p",
    "كو_سبيتش_تولس_ج_2_ب_ج_2_ب_G_2_ب_جلب_ميكاب": "ko_speech_tools.g2p.g2p.G2p.get_mecab",
    "كو_سبيتش_تولس_ج_2_ب_ج_2_ب_G_2_ب_يديومس": "ko_speech_tools.g2p.g2p.G2p.idioms",
    "كو_سبيتش_تولس_ج_2_ب_ريجولار_لينك_1": "ko_speech_tools.g2p.regular.link1",
    "كو_سبيتش_تولس_ج_2_ب_ريجولار_لينك_2": "ko_speech_tools.g2p.regular.link2",
    "كو_سبيتش_تولس_ج_2_ب_ريجولار_لينك_3": "ko_speech_tools.g2p.regular.link3",
    "كو_سبيتش_تولس_ج_2_ب_ريجولار_لينك_4": "ko_speech_tools.g2p.regular.link4",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_بالاتاليز": "ko_speech_tools.g2p.special.palatalize",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_بالب": "ko_speech_tools.g2p.special.balb",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_جامو": "ko_speech_tools.g2p.special.jamo",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_جوسا_وي": "ko_speech_tools.g2p.special.josa_ui",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_جيو": "ko_speech_tools.g2p.special.jyeo",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_ريولبيوب": "ko_speech_tools.g2p.special.rieulbieub",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_ريولجيوك": "ko_speech_tools.g2p.special.rieulgiyeok",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_فويل_وي": "ko_speech_tools.g2p.special.vowel_ui",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_فيرب_نيون": "ko_speech_tools.g2p.special.verb_nieun",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_كونسونانت_وي": "ko_speech_tools.g2p.special.consonant_ui",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_موديفينج_ريول": "ko_speech_tools.g2p.special.modifying_rieul",
    "كو_سبيتش_تولس_ج_2_ب_سبيسيال_ي": "ko_speech_tools.g2p.special.ye",
    "كو_سبيتش_تولس_ج_2_ب_كموديكت_CMU_قاموس": "ko_speech_tools.g2p.cmudict.CMUDict",
    "كو_سبيتش_تولس_ج_2_ب_نوميرالس_بروسيس_نوم": "ko_speech_tools.g2p.numerals.process_num",
    "كو_سبيتش_تولس_ج_2_ب_نوميرالس_كونفيرت_نوم": "ko_speech_tools.g2p.numerals.convert_num",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_إلى_تشوسيونج": "ko_speech_tools.g2p.utils.to_choseong",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_إلى_جونجسيونج": "ko_speech_tools.g2p.utils.to_jongseong",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_إلى_جونجسيونج_2": "ko_speech_tools.g2p.utils.to_jungseong",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_ادجوست": "ko_speech_tools.g2p.utils.adjust",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_انوتات": "ko_speech_tools.g2p.utils.annotate",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_بارس_تابل": "ko_speech_tools.g2p.utils.parse_table",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_جلب_رول_يد_2_نص": "ko_speech_tools.g2p.utils.get_rule_id2text",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_جلوس": "ko_speech_tools.g2p.utils.gloss",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_جمّع": "ko_speech_tools.g2p.utils.group",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_ريكونستروكت": "ko_speech_tools.g2p.utils.reconstruct",
    "كو_سبيتش_تولس_ج_2_ب_وتيلس_كومبوس": "ko_speech_tools.g2p.utils.compose",
    "كو_سبيتش_تولس_ج_2_ب_ينجليش_كونفيرت_ينج": "ko_speech_tools.g2p.english.convert_eng",
    "كو_سبيتش_تولس_جامو_ج_2_ه": "ko_speech_tools.jamo.j2h",
    "كو_سبيتش_تولس_جامو_ج_2_هكج": "ko_speech_tools.jamo.j2hcj",
    "كو_سبيتش_تولس_جامو_جامو_إلى_هانجول": "ko_speech_tools.jamo.jamo_to_hangul",
    "كو_سبيتش_تولس_جامو_جامو_إلى_هكج": "ko_speech_tools.jamo.jamo_to_hcj",
    "كو_سبيتش_تولس_جامو_جلب_جامو_كلاس": "ko_speech_tools.jamo.get_jamo_class",
    "كو_سبيتش_تولس_جامو_ديكومبوس_جامو": "ko_speech_tools.jamo.decompose_jamo",
    "كو_سبيتش_تولس_جامو_سينث_هانجول": "ko_speech_tools.jamo.synth_hangul",
    "كو_سبيتش_تولس_جامو_كومبوس_جامو": "ko_speech_tools.jamo.compose_jamo",
    "كو_سبيتش_تولس_جامو_ه_2_ج": "ko_speech_tools.jamo.h2j",
    "كو_سبيتش_تولس_جامو_هانجول_إلى_جامو": "ko_speech_tools.jamo.hangul_to_jamo",
    "كو_سبيتش_تولس_جامو_هكج_2_ج": "ko_speech_tools.jamo.hcj2j",
    "كو_سبيتش_تولس_جامو_هكج_إلى_جامو": "ko_speech_tools.jamo.hcj_to_jamo",
    "كو_سبيتش_تولس_جامو_هل_جامو": "ko_speech_tools.jamo.is_jamo",
    "كو_سبيتش_تولس_جامو_هل_جامو_كومباوند": "ko_speech_tools.jamo.is_jamo_compound",
    "كو_سبيتش_تولس_جامو_هل_جامو_موديرن": "ko_speech_tools.jamo.is_jamo_modern",
    "كو_سبيتش_تولس_جامو_هل_هانجول_حرف": "ko_speech_tools.jamo.is_hangul_char",
    "كو_سبيتش_تولس_جامو_هل_هكج": "ko_speech_tools.jamo.is_hcj",
    "كو_سبيتش_تولس_جامو_هل_هكج_موديرن": "ko_speech_tools.jamo.is_hcj_modern",
    "كو_سبيتش_تولس_جامو_ينفاليد_جامو_خطأ": "ko_speech_tools.jamo.InvalidJamoError",
    "كو_سبيتش_تولس_رومانيز_هانجول_رومانيز": "ko_speech_tools.romanize.hangul_romanize",
}

KO_SPEECH_TOOLS_CONSTS = {
    "كو_سبيتش_تولس_ج_2_ب_نوميرالس_BOUND_NOUNS": "ko_speech_tools.g2p.numerals.BOUND_NOUNS",
    "كو_سبيتش_تولس_جامو_TYPE_تشيكينج": "ko_speech_tools.jamo.TYPE_CHECKING",
}

IMPORT_MODULES = ['ko_speech_tools', 'ko_speech_tools.g2p.cmudict', 'ko_speech_tools.g2p.english', 'ko_speech_tools.g2p.g2p', 'ko_speech_tools.g2p.numerals', 'ko_speech_tools.g2p.regular', 'ko_speech_tools.g2p.special', 'ko_speech_tools.g2p.utils', 'ko_speech_tools.jamo', 'ko_speech_tools.romanize']
IMPORT_CHECK = r"(?<![\w.])(?:ko_speech_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KO_SPEECH_TOOLS_HELP = [
    "# ko_speech_tools - مكتبة ko_speech_tools للغة APL",
]

_KO_SPEECH_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ko_speech_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KO_SPEECH_TOOLS_CONSTS:
        return KO_SPEECH_TOOLS_CONSTS[word]
    if word in KO_SPEECH_TOOLS_FUNCS:
        return KO_SPEECH_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KO_SPEECH_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KO_SPEECH_TOOLS_TOKEN.sub(_ko_speech_tools_replace, text)
