"""مولّد تلقائياً — مكتبة filestack_python لـ APL.

مكتبة filestack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية filestack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILESTACK_PYTHON_FUNCS = {
    "فيليستاك_CFG": "filestack.CFG",
    "فيليستاك_ترافاريتس_فاليدات_وبلود_تاجس": "filestack.trafarets.validate_upload_tags",
    "فيليستاك_موديلس_اوديوفيسوال_اوديو_فيسوال": "filestack.models.audiovisual.AudioVisual",
    "فيليستاك_موديلس_اوديوفيسوال_اوديو_فيسوال_إلى_فيليلينك": "filestack.models.audiovisual.AudioVisual.to_filelink",
    "فيليستاك_موديلس_ترانسفورماتيون_ترانسفورماتيون": "filestack.models.transformation.Transformation",
    "فيليستاك_موديلس_سيكوريتي_سيكوريتي": "filestack.models.security.Security",
    "فيليستاك_موديلس_سيكوريتي_سيكوريتي_اس_ورل_نص": "filestack.models.security.Security.as_url_string",
    "فيليستاك_موديلس_فيليلينك_فيليلينك": "filestack.models.filelink.Filelink",
    "فيليستاك_موديلس_فيليلينك_فيليلينك_احذف": "filestack.models.filelink.Filelink.delete",
    "فيليستاك_موديلس_فيليلينك_فيليلينك_ميتاداتا": "filestack.models.filelink.Filelink.metadata",
    "فيليستاك_موديلس_فيليلينك_فيليلينك_وفيروريت": "filestack.models.filelink.Filelink.overwrite",
    "فيليستاك_موديلس_كلينت_كلينت": "filestack.models.client.Client",
    "فيليستاك_موديلس_كلينت_كلينت_اضمم": "filestack.models.client.Client.zip",
    "فيليستاك_موديلس_كلينت_كلينت_ترانسفورم_يكستيرنال": "filestack.models.client.Client.transform_external",
    "فيليستاك_موديلس_كلينت_كلينت_وبلود": "filestack.models.client.Client.upload",
    "فيليستاك_موديلس_كلينت_كلينت_وبلود_ورل": "filestack.models.client.Client.upload_url",
    "فيليستاك_موديلس_كلينت_كلينت_ورلسكرينشوت": "filestack.models.client.Client.urlscreenshot",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين": "filestack.mixins.common.CommonMixin",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_تاجس": "filestack.mixins.common.CommonMixin.tags",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_جلب_كونتينت": "filestack.mixins.common.CommonMixin.get_content",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_دونلود": "filestack.mixins.common.CommonMixin.download",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_ستور": "filestack.mixins.common.CommonMixin.store",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_سفو": "filestack.mixins.common.CommonMixin.sfw",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_سيجنيد_ورل": "filestack.mixins.common.CommonMixin.signed_url",
    "فيليستاك_ميكسينس_كومون_كومون_ميكسين_وكر": "filestack.mixins.common.CommonMixin.ocr",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين": "filestack.mixins.imagetransformation.ImageTransformationMixin",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اسي": "filestack.mixins.imagetransformation.ImageTransformationMixin.ascii",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اضمم": "filestack.mixins.imagetransformation.ImageTransformationMixin.zip",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اف_كونفيرت": "filestack.mixins.imagetransformation.ImageTransformationMixin.av_convert",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_انيمات": "filestack.mixins.imagetransformation.ImageTransformationMixin.animate",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اوتو_يماج": "filestack.mixins.imagetransformation.ImageTransformationMixin.auto_image",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بارتيال_بلور": "filestack.mixins.imagetransformation.ImageTransformationMixin.partial_blur",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بارتيال_بيكسيلات": "filestack.mixins.imagetransformation.ImageTransformationMixin.partial_pixelate",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بدف_كونفيرت": "filestack.mixins.imagetransformation.ImageTransformationMixin.pdf_convert",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بدف_معلومات": "filestack.mixins.imagetransformation.ImageTransformationMixin.pdf_info",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بدفكريت": "filestack.mixins.imagetransformation.ImageTransformationMixin.pdfcreate",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بلاكوهيت": "filestack.mixins.imagetransformation.ImageTransformationMixin.blackwhite",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بلور": "filestack.mixins.imagetransformation.ImageTransformationMixin.blur",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بوردير": "filestack.mixins.imagetransformation.ImageTransformationMixin.border",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بولارويد": "filestack.mixins.imagetransformation.ImageTransformationMixin.polaroid",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بيكسيلات": "filestack.mixins.imagetransformation.ImageTransformationMixin.pixelate",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بيكسيلات_فاسيس": "filestack.mixins.imagetransformation.ImageTransformationMixin.pixelate_faces",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_تورن_يدجيس": "filestack.mixins.imagetransformation.ImageTransformationMixin.torn_edges",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_دوك_إلى_يماجيس": "filestack.mixins.imagetransformation.ImageTransformationMixin.doc_to_images",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_دوّر": "filestack.mixins.imagetransformation.ImageTransformationMixin.rotate",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ديتيكت_فاسيس": "filestack.mixins.imagetransformation.ImageTransformationMixin.detect_faces",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_راوند_كورنيرس": "filestack.mixins.imagetransformation.ImageTransformationMixin.round_corners",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ريدي": "filestack.mixins.imagetransformation.ImageTransformationMixin.redeye",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ريسيز": "filestack.mixins.imagetransformation.ImageTransformationMixin.resize",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_سمارت_كروب": "filestack.mixins.imagetransformation.ImageTransformationMixin.smart_crop",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_سيبيا": "filestack.mixins.imagetransformation.ImageTransformationMixin.sepia",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_سيركل": "filestack.mixins.imagetransformation.ImageTransformationMixin.circle",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_شادو": "filestack.mixins.imagetransformation.ImageTransformationMixin.shadow",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_شاربين": "filestack.mixins.imagetransformation.ImageTransformationMixin.sharpen",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فالباك": "filestack.mixins.imagetransformation.ImageTransformationMixin.fallback",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فلوب": "filestack.mixins.imagetransformation.ImageTransformationMixin.flop",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فليب": "filestack.mixins.imagetransformation.ImageTransformationMixin.flip",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فيجنيت": "filestack.mixins.imagetransformation.ImageTransformationMixin.vignette",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فيليتيب_كونفيرسيون": "filestack.mixins.imagetransformation.ImageTransformationMixin.filetype_conversion",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كروب": "filestack.mixins.imagetransformation.ImageTransformationMixin.crop",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كروب_فاسيس": "filestack.mixins.imagetransformation.ImageTransformationMixin.crop_faces",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كواليتي": "filestack.mixins.imagetransformation.ImageTransformationMixin.quality",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كولاج": "filestack.mixins.imagetransformation.ImageTransformationMixin.collage",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مودولات": "filestack.mixins.imagetransformation.ImageTransformationMixin.modulate",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مونوتشروم": "filestack.mixins.imagetransformation.ImageTransformationMixin.monochrome",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مينيفي_جس": "filestack.mixins.imagetransformation.ImageTransformationMixin.minify_js",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مينيفي_كس": "filestack.mixins.imagetransformation.ImageTransformationMixin.minify_css",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_نو_ميتاداتا": "filestack.mixins.imagetransformation.ImageTransformationMixin.no_metadata",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_نيجاتيف": "filestack.mixins.imagetransformation.ImageTransformationMixin.negative",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_واتيرمارك": "filestack.mixins.imagetransformation.ImageTransformationMixin.watermark",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_وبسكال": "filestack.mixins.imagetransformation.ImageTransformationMixin.upscale",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ويل_بينت": "filestack.mixins.imagetransformation.ImageTransformationMixin.oil_paint",
    "فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ينهانك": "filestack.mixins.imagetransformation.ImageTransformationMixin.enhance",
    "فيليستاك_هيلبيرس_تشيك_بودي": "filestack.helpers.check_body",
    "فيليستاك_هيلبيرس_تشيك_هيديرس": "filestack.helpers.check_headers",
    "فيليستاك_هيلبيرس_فيريفي_ويبهوك_سيجناتور": "filestack.helpers.verify_webhook_signature",
    "فيليستاك_وبلودس_مولتيبارت_ماك_تشونكس": "filestack.uploads.multipart.make_chunks",
    "فيليستاك_وبلودس_مولتيبارت_مقطع": "filestack.uploads.multipart.Chunk",
    "فيليستاك_وبلودس_مولتيبارت_مولتيبارت_ريكويست": "filestack.uploads.multipart.multipart_request",
    "فيليستاك_وبلودس_مولتيبارت_مولتيبارت_وبلود": "filestack.uploads.multipart.multipart_upload",
    "فيليستاك_وبلودس_مولتيبارت_وبلود_مقطع": "filestack.uploads.multipart.upload_chunk",
    "فيليستاك_وبلودس_يكستيرنال_ورل_وبلود_يكستيرنال_ورل": "filestack.uploads.external_url.upload_external_url",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_ديكريس_مقطع_حجم": "filestack.uploads.intelligent_ingestion.decrease_chunk_size",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_وبلود": "filestack.uploads.intelligent_ingestion.upload",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_وبلود_جزء": "filestack.uploads.intelligent_ingestion.upload_part",
    "فيليستاك_وتيلس_ريتورن_ترانسفورم_تاسك": "filestack.utils.return_transform_task",
    "فيليستاك_وتيلس_ريكويستس_غلاف": "filestack.utils.RequestsWrapper",
    "فيليستاك_وتيلس_ريكويستس_غلاف_هاندل_ريكويست": "filestack.utils.RequestsWrapper.handle_request",
    "فيليستاك_وتيلس_فريد_يد": "filestack.utils.unique_id",
    "فيليستاك_يكسيبتيونس_فيليستاك_HTTP_خطأ": "filestack.exceptions.FilestackHTTPError",
}

FILESTACK_PYTHON_CONSTS = {
    "فيليستاك_CFG_API_URL": "filestack.CFG.API_URL",
    "فيليستاك_CFG_افتراضي_CHUNK_SIZE": "filestack.CFG.DEFAULT_CHUNK_SIZE",
    "فيليستاك_CFG_افتراضي_وبلود_ميميتيب": "filestack.CFG.DEFAULT_UPLOAD_MIMETYPE",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_CHUNK_SIZE": "filestack.uploads.intelligent_ingestion.CHUNK_SIZE",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_MAX_DELAY": "filestack.uploads.intelligent_ingestion.MAX_DELAY",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_MB": "filestack.uploads.intelligent_ingestion.MB",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_MIN_CHUNK_SIZE": "filestack.uploads.intelligent_ingestion.MIN_CHUNK_SIZE",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_NUM_ثريدس": "filestack.uploads.intelligent_ingestion.NUM_THREADS",
    "فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_افتراضي_PART_SIZE": "filestack.uploads.intelligent_ingestion.DEFAULT_PART_SIZE",
}

IMPORT_MODULES = ['filestack', 'filestack.exceptions', 'filestack.helpers', 'filestack.mixins.common', 'filestack.mixins.imagetransformation', 'filestack.models.audiovisual', 'filestack.models.client', 'filestack.models.filelink', 'filestack.models.security', 'filestack.models.transformation', 'filestack.trafarets', 'filestack.uploads.external_url', 'filestack.uploads.intelligent_ingestion', 'filestack.uploads.multipart', 'filestack.utils']
IMPORT_CHECK = r"(?<![\w.])(?:filestack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILESTACK_PYTHON_HELP = [
    "# filestack_python - مكتبة filestack للغة APL",
]

_FILESTACK_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _filestack_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILESTACK_PYTHON_CONSTS:
        return FILESTACK_PYTHON_CONSTS[word]
    if word in FILESTACK_PYTHON_FUNCS:
        return FILESTACK_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILESTACK_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILESTACK_PYTHON_TOKEN.sub(_filestack_python_replace, text)
