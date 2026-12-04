"""مولّد تلقائياً — مكتبة webvtt_py لـ APL.

مكتبة webvtt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webvtt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBVTT_PY_FUNCS = {
    "ويبفت_سبف_SBV_كوي_بلوك": "webvtt.sbv.SBVCueBlock",
    "ويبفت_سبف_SBV_كوي_بلوك_فروم_أسطر": "webvtt.sbv.SBVCueBlock.from_lines",
    "ويبفت_سبف_SBV_كوي_بلوك_هل_فاليد": "webvtt.sbv.SBVCueBlock.is_valid",
    "ويبفت_سبف_اكتب": "webvtt.sbv.write",
    "ويبفت_سبف_بارس": "webvtt.sbv.parse",
    "ويبفت_سرت_SRT_كوي_بلوك": "webvtt.srt.SRTCueBlock",
    "ويبفت_سرت_SRT_كوي_بلوك_فروم_أسطر": "webvtt.srt.SRTCueBlock.from_lines",
    "ويبفت_سرت_SRT_كوي_بلوك_هل_فاليد": "webvtt.srt.SRTCueBlock.is_valid",
    "ويبفت_سرت_اكتب": "webvtt.srt.write",
    "ويبفت_سرت_بارس": "webvtt.srt.parse",
    "ويبفت_سرت_بارس_كابتيونس": "webvtt.srt.parse_captions",
    "ويبفت_سرت_هل_فاليد_كونتينت": "webvtt.srt.is_valid_content",
    "ويبفت_سيجمينتير_اكتب_سيجمينتس": "webvtt.segmenter.write_segments",
    "ويبفت_سيجمينتير_اكتب_مانيفيست": "webvtt.segmenter.write_manifest",
    "ويبفت_سيجمينتير_سيجمينت": "webvtt.segmenter.segment",
    "ويبفت_سيجمينتير_شريحة_سيجمينتس": "webvtt.segmenter.slice_segments",
    "ويبفت_فت_إلى_نص": "webvtt.vtt.to_str",
    "ويبفت_فت_اكتب": "webvtt.vtt.write",
    "ويبفت_فت_بارس": "webvtt.vtt.parse",
    "ويبفت_فت_بارس_عناصر": "webvtt.vtt.parse_items",
    "ويبفت_فت_بارس_عنصر": "webvtt.vtt.parse_item",
    "ويبفت_فت_بارسير_اوتبوت": "webvtt.vtt.ParserOutput",
    "ويبفت_فت_بارسير_اوتبوت_فروم_بيانات": "webvtt.vtt.ParserOutput.from_data",
    "ويبفت_فت_هل_فاليد_كونتينت": "webvtt.vtt.is_valid_content",
    "ويبفت_فت_ويب_VTT_ريجيون_بلوك": "webvtt.vtt.WebVTTRegionBlock",
    "ويبفت_فت_ويب_VTT_ريجيون_بلوك_فورمات_أسطر": "webvtt.vtt.WebVTTRegionBlock.format_lines",
    "ويبفت_فت_ويب_VTT_ريجيون_بلوك_هل_فاليد": "webvtt.vtt.WebVTTRegionBlock.is_valid",
    "ويبفت_فت_ويب_VTT_ستيل_بلوك": "webvtt.vtt.WebVTTStyleBlock",
    "ويبفت_فت_ويب_VTT_ستيل_بلوك_فروم_أسطر": "webvtt.vtt.WebVTTStyleBlock.from_lines",
    "ويبفت_فت_ويب_VTT_ستيل_بلوك_فورمات_أسطر": "webvtt.vtt.WebVTTStyleBlock.format_lines",
    "ويبفت_فت_ويب_VTT_ستيل_بلوك_هل_فاليد": "webvtt.vtt.WebVTTStyleBlock.is_valid",
    "ويبفت_فت_ويب_VTT_كومينت_بلوك": "webvtt.vtt.WebVTTCommentBlock",
    "ويبفت_فت_ويب_VTT_كومينت_بلوك_فروم_أسطر": "webvtt.vtt.WebVTTCommentBlock.from_lines",
    "ويبفت_فت_ويب_VTT_كومينت_بلوك_فورمات_أسطر": "webvtt.vtt.WebVTTCommentBlock.format_lines",
    "ويبفت_فت_ويب_VTT_كومينت_بلوك_هل_فاليد": "webvtt.vtt.WebVTTCommentBlock.is_valid",
    "ويبفت_فت_ويب_VTT_كوي_بلوك": "webvtt.vtt.WebVTTCueBlock",
    "ويبفت_فت_ويب_VTT_كوي_بلوك_فروم_أسطر": "webvtt.vtt.WebVTTCueBlock.from_lines",
    "ويبفت_فت_ويب_VTT_كوي_بلوك_فورمات_أسطر": "webvtt.vtt.WebVTTCueBlock.format_lines",
    "ويبفت_فت_ويب_VTT_كوي_بلوك_هل_فاليد": "webvtt.vtt.WebVTTCueBlock.is_valid",
    "ويبفت_كلي_مين": "webvtt.cli.main",
    "ويبفت_موديلس_بارس_يسوي": "webvtt.models.ParseIssue",
    "ويبفت_موديلس_تيميستامب": "webvtt.models.Timestamp",
    "ويبفت_موديلس_تيميستامب_إلى_صف": "webvtt.models.Timestamp.to_tuple",
    "ويبفت_موديلس_تيميستامب_فروم_ثوانٍ": "webvtt.models.Timestamp.from_seconds",
    "ويبفت_موديلس_تيميستامب_فروم_نص": "webvtt.models.Timestamp.from_string",
    "ويبفت_موديلس_تيميستامب_ين_ثوانٍ": "webvtt.models.Timestamp.in_seconds",
    "ويبفت_موديلس_تيميستامب_ين_ميليسيكوندس": "webvtt.models.Timestamp.in_milliseconds",
    "ويبفت_موديلس_ريجيون": "webvtt.models.Region",
    "ويبفت_موديلس_ريجيون_فروم_نص": "webvtt.models.Region.from_string",
    "ويبفت_موديلس_ستيل": "webvtt.models.Style",
    "ويبفت_موديلس_فاليداتيون_يسوي": "webvtt.models.ValidationIssue",
    "ويبفت_موديلس_كابتيون": "webvtt.models.Caption",
    "ويبفت_موديلس_كابتيون_انسخ": "webvtt.models.Caption.copy",
    "ويبفت_موديلس_كابتيون_شيفت": "webvtt.models.Caption.shift",
    "ويبفت_موديلس_كوي_سيتينجس": "webvtt.models.CueSettings",
    "ويبفت_موديلس_كوي_سيتينجس_فروم_نص": "webvtt.models.CueSettings.from_string",
    "ويبفت_وتيلس_تكرار_بلوكس_من_أسطر": "webvtt.utils.iter_blocks_of_lines",
    "ويبفت_وتيلس_ملف_غلاف": "webvtt.utils.FileWrapper",
    "ويبفت_وتيلس_ملف_غلاف_افتح": "webvtt.utils.FileWrapper.open",
    "ويبفت_وتيلس_ملف_غلاف_ديتيكت_بوم_ينكودينج": "webvtt.utils.FileWrapper.detect_bom_encoding",
    "ويبفت_ويبفت_ويب_VTT": "webvtt.webvtt.WebVTT",
    "ويبفت_ويبفت_ويب_VTT_إلى_نص": "webvtt.webvtt.WebVTT.to_string",
    "ويبفت_ويبفت_ويب_VTT_اقرأ": "webvtt.webvtt.WebVTT.read",
    "ويبفت_ويبفت_ويب_VTT_اقرأ_بوفير": "webvtt.webvtt.WebVTT.read_buffer",
    "ويبفت_ويبفت_ويب_VTT_اكتب": "webvtt.webvtt.WebVTT.write",
    "ويبفت_ويبفت_ويب_VTT_انسخ": "webvtt.webvtt.WebVTT.copy",
    "ويبفت_ويبفت_ويب_VTT_تزامن": "webvtt.webvtt.WebVTT.sync",
    "ويبفت_ويبفت_ويب_VTT_تشانج_فراميرات": "webvtt.webvtt.WebVTT.change_framerate",
    "ويبفت_ويبفت_ويب_VTT_تكرار_شريحة": "webvtt.webvtt.WebVTT.iter_slice",
    "ويبفت_ويبفت_ويب_VTT_رتّب": "webvtt.webvtt.WebVTT.sort",
    "ويبفت_ويبفت_ويب_VTT_ساف": "webvtt.webvtt.WebVTT.save",
    "ويبفت_ويبفت_ويب_VTT_ساف_اس_سبف": "webvtt.webvtt.WebVTT.save_as_sbv",
    "ويبفت_ويبفت_ويب_VTT_ساف_اس_سرت": "webvtt.webvtt.WebVTT.save_as_srt",
    "ويبفت_ويبفت_ويب_VTT_شيفت": "webvtt.webvtt.WebVTT.shift",
    "ويبفت_ويبفت_ويب_VTT_فاليدات": "webvtt.webvtt.WebVTT.validate",
    "ويبفت_ويبفت_ويب_VTT_فروم_بوفير": "webvtt.webvtt.WebVTT.from_buffer",
    "ويبفت_ويبفت_ويب_VTT_فروم_سبف": "webvtt.webvtt.WebVTT.from_sbv",
    "ويبفت_ويبفت_ويب_VTT_فروم_سرت": "webvtt.webvtt.WebVTT.from_srt",
    "ويبفت_ويبفت_ويب_VTT_فروم_نص": "webvtt.webvtt.WebVTT.from_string",
    "ويبفت_يرورس_مالفورميد_ريجيون_خطأ": "webvtt.errors.MalformedRegionError",
    "ويبفت_يرورس_مالفورميد_كابتيون_خطأ": "webvtt.errors.MalformedCaptionError",
    "ويبفت_يرورس_مالفورميد_ملف_خطأ": "webvtt.errors.MalformedFileError",
    "ويبفت_يرورس_ميسينج_فيلينام_خطأ": "webvtt.errors.MissingFilenameError",
    "ويبفت_يرورس_ويب_VTT_خطأ": "webvtt.errors.WebVTTError",
}

WEBVTT_PY_CONSTS = {
    "ويبفت_سيجمينتير_افتراضي_ثوانٍ": "webvtt.segmenter.DEFAULT_SECONDS",
    "ويبفت_سيجمينتير_افتراضي_مبيجتس": "webvtt.segmenter.DEFAULT_MPEGTS",
    "ويبفت_ويبفت_افتراضي_ينكودينج": "webvtt.webvtt.DEFAULT_ENCODING",
}

IMPORT_MODULES = ['webvtt', 'webvtt.cli', 'webvtt.errors', 'webvtt.models', 'webvtt.sbv', 'webvtt.segmenter', 'webvtt.srt', 'webvtt.utils', 'webvtt.vtt', 'webvtt.webvtt']
IMPORT_CHECK = r"(?<![\w.])(?:webvtt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBVTT_PY_HELP = [
    "# webvtt_py - مكتبة webvtt للغة APL",
]

_WEBVTT_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webvtt_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBVTT_PY_CONSTS:
        return WEBVTT_PY_CONSTS[word]
    if word in WEBVTT_PY_FUNCS:
        return WEBVTT_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBVTT_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBVTT_PY_TOKEN.sub(_webvtt_py_replace, text)
