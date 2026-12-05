# مكتبة filestack_python للغة APL

مكتبة filestack للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `filestack`.

## التثبيت

```
عمار مكتبة تحميل filestack_python
```

أو من داخل مشروعك:

```apl
استورد filestack
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `filestack`، فلازم تكون متسطبة:

```
pip install filestack-python
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 90، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيليستاك_CFG` | `filestack.CFG` | دالة |
| `فيليستاك_ترافاريتس_فاليدات_وبلود_تاجس` | `filestack.trafarets.validate_upload_tags` | دالة |
| `فيليستاك_موديلس_اوديوفيسوال_اوديو_فيسوال` | `filestack.models.audiovisual.AudioVisual` | دالة |
| `فيليستاك_موديلس_اوديوفيسوال_اوديو_فيسوال_إلى_فيليلينك` | `filestack.models.audiovisual.AudioVisual.to_filelink` | دالة |
| `فيليستاك_موديلس_ترانسفورماتيون_ترانسفورماتيون` | `filestack.models.transformation.Transformation` | دالة |
| `فيليستاك_موديلس_سيكوريتي_سيكوريتي` | `filestack.models.security.Security` | دالة |
| `فيليستاك_موديلس_سيكوريتي_سيكوريتي_اس_ورل_نص` | `filestack.models.security.Security.as_url_string` | دالة |
| `فيليستاك_موديلس_فيليلينك_فيليلينك` | `filestack.models.filelink.Filelink` | دالة |
| `فيليستاك_موديلس_فيليلينك_فيليلينك_احذف` | `filestack.models.filelink.Filelink.delete` | دالة |
| `فيليستاك_موديلس_فيليلينك_فيليلينك_ميتاداتا` | `filestack.models.filelink.Filelink.metadata` | دالة |
| `فيليستاك_موديلس_فيليلينك_فيليلينك_وفيروريت` | `filestack.models.filelink.Filelink.overwrite` | دالة |
| `فيليستاك_موديلس_كلينت_كلينت` | `filestack.models.client.Client` | دالة |
| `فيليستاك_موديلس_كلينت_كلينت_اضمم` | `filestack.models.client.Client.zip` | دالة |
| `فيليستاك_موديلس_كلينت_كلينت_ترانسفورم_يكستيرنال` | `filestack.models.client.Client.transform_external` | دالة |
| `فيليستاك_موديلس_كلينت_كلينت_وبلود` | `filestack.models.client.Client.upload` | دالة |
| `فيليستاك_موديلس_كلينت_كلينت_وبلود_ورل` | `filestack.models.client.Client.upload_url` | دالة |
| `فيليستاك_موديلس_كلينت_كلينت_ورلسكرينشوت` | `filestack.models.client.Client.urlscreenshot` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين` | `filestack.mixins.common.CommonMixin` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_تاجس` | `filestack.mixins.common.CommonMixin.tags` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_جلب_كونتينت` | `filestack.mixins.common.CommonMixin.get_content` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_دونلود` | `filestack.mixins.common.CommonMixin.download` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_ستور` | `filestack.mixins.common.CommonMixin.store` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_سفو` | `filestack.mixins.common.CommonMixin.sfw` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_سيجنيد_ورل` | `filestack.mixins.common.CommonMixin.signed_url` | دالة |
| `فيليستاك_ميكسينس_كومون_كومون_ميكسين_وكر` | `filestack.mixins.common.CommonMixin.ocr` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين` | `filestack.mixins.imagetransformation.ImageTransformationMixin` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اسي` | `filestack.mixins.imagetransformation.ImageTransformationMixin.ascii` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اضمم` | `filestack.mixins.imagetransformation.ImageTransformationMixin.zip` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اف_كونفيرت` | `filestack.mixins.imagetransformation.ImageTransformationMixin.av_convert` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_انيمات` | `filestack.mixins.imagetransformation.ImageTransformationMixin.animate` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_اوتو_يماج` | `filestack.mixins.imagetransformation.ImageTransformationMixin.auto_image` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بارتيال_بلور` | `filestack.mixins.imagetransformation.ImageTransformationMixin.partial_blur` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بارتيال_بيكسيلات` | `filestack.mixins.imagetransformation.ImageTransformationMixin.partial_pixelate` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بدف_كونفيرت` | `filestack.mixins.imagetransformation.ImageTransformationMixin.pdf_convert` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بدف_معلومات` | `filestack.mixins.imagetransformation.ImageTransformationMixin.pdf_info` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بدفكريت` | `filestack.mixins.imagetransformation.ImageTransformationMixin.pdfcreate` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بلاكوهيت` | `filestack.mixins.imagetransformation.ImageTransformationMixin.blackwhite` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بلور` | `filestack.mixins.imagetransformation.ImageTransformationMixin.blur` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بوردير` | `filestack.mixins.imagetransformation.ImageTransformationMixin.border` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بولارويد` | `filestack.mixins.imagetransformation.ImageTransformationMixin.polaroid` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بيكسيلات` | `filestack.mixins.imagetransformation.ImageTransformationMixin.pixelate` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_بيكسيلات_فاسيس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.pixelate_faces` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_تورن_يدجيس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.torn_edges` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_دوك_إلى_يماجيس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.doc_to_images` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_دوّر` | `filestack.mixins.imagetransformation.ImageTransformationMixin.rotate` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ديتيكت_فاسيس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.detect_faces` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_راوند_كورنيرس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.round_corners` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ريدي` | `filestack.mixins.imagetransformation.ImageTransformationMixin.redeye` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ريسيز` | `filestack.mixins.imagetransformation.ImageTransformationMixin.resize` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_سمارت_كروب` | `filestack.mixins.imagetransformation.ImageTransformationMixin.smart_crop` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_سيبيا` | `filestack.mixins.imagetransformation.ImageTransformationMixin.sepia` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_سيركل` | `filestack.mixins.imagetransformation.ImageTransformationMixin.circle` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_شادو` | `filestack.mixins.imagetransformation.ImageTransformationMixin.shadow` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_شاربين` | `filestack.mixins.imagetransformation.ImageTransformationMixin.sharpen` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فالباك` | `filestack.mixins.imagetransformation.ImageTransformationMixin.fallback` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فلوب` | `filestack.mixins.imagetransformation.ImageTransformationMixin.flop` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فليب` | `filestack.mixins.imagetransformation.ImageTransformationMixin.flip` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فيجنيت` | `filestack.mixins.imagetransformation.ImageTransformationMixin.vignette` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_فيليتيب_كونفيرسيون` | `filestack.mixins.imagetransformation.ImageTransformationMixin.filetype_conversion` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كروب` | `filestack.mixins.imagetransformation.ImageTransformationMixin.crop` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كروب_فاسيس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.crop_faces` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كواليتي` | `filestack.mixins.imagetransformation.ImageTransformationMixin.quality` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_كولاج` | `filestack.mixins.imagetransformation.ImageTransformationMixin.collage` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مودولات` | `filestack.mixins.imagetransformation.ImageTransformationMixin.modulate` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مونوتشروم` | `filestack.mixins.imagetransformation.ImageTransformationMixin.monochrome` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مينيفي_جس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.minify_js` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_مينيفي_كس` | `filestack.mixins.imagetransformation.ImageTransformationMixin.minify_css` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_نو_ميتاداتا` | `filestack.mixins.imagetransformation.ImageTransformationMixin.no_metadata` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_نيجاتيف` | `filestack.mixins.imagetransformation.ImageTransformationMixin.negative` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_واتيرمارك` | `filestack.mixins.imagetransformation.ImageTransformationMixin.watermark` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_وبسكال` | `filestack.mixins.imagetransformation.ImageTransformationMixin.upscale` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ويل_بينت` | `filestack.mixins.imagetransformation.ImageTransformationMixin.oil_paint` | دالة |
| `فيليستاك_ميكسينس_يماجيترانسفورماتيون_يماج_ترانسفورماتيون_ميكسين_ينهانك` | `filestack.mixins.imagetransformation.ImageTransformationMixin.enhance` | دالة |
| `فيليستاك_هيلبيرس_تشيك_بودي` | `filestack.helpers.check_body` | دالة |
| `فيليستاك_هيلبيرس_تشيك_هيديرس` | `filestack.helpers.check_headers` | دالة |
| `فيليستاك_هيلبيرس_فيريفي_ويبهوك_سيجناتور` | `filestack.helpers.verify_webhook_signature` | دالة |
| `فيليستاك_وبلودس_مولتيبارت_ماك_تشونكس` | `filestack.uploads.multipart.make_chunks` | دالة |
| `فيليستاك_وبلودس_مولتيبارت_مقطع` | `filestack.uploads.multipart.Chunk` | دالة |
| `فيليستاك_وبلودس_مولتيبارت_مولتيبارت_ريكويست` | `filestack.uploads.multipart.multipart_request` | دالة |
| `فيليستاك_وبلودس_مولتيبارت_مولتيبارت_وبلود` | `filestack.uploads.multipart.multipart_upload` | دالة |
| `فيليستاك_وبلودس_مولتيبارت_وبلود_مقطع` | `filestack.uploads.multipart.upload_chunk` | دالة |
| `فيليستاك_وبلودس_يكستيرنال_ورل_وبلود_يكستيرنال_ورل` | `filestack.uploads.external_url.upload_external_url` | دالة |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_ديكريس_مقطع_حجم` | `filestack.uploads.intelligent_ingestion.decrease_chunk_size` | دالة |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_وبلود` | `filestack.uploads.intelligent_ingestion.upload` | دالة |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_وبلود_جزء` | `filestack.uploads.intelligent_ingestion.upload_part` | دالة |
| `فيليستاك_وتيلس_ريتورن_ترانسفورم_تاسك` | `filestack.utils.return_transform_task` | دالة |
| `فيليستاك_وتيلس_ريكويستس_غلاف` | `filestack.utils.RequestsWrapper` | دالة |
| `فيليستاك_وتيلس_ريكويستس_غلاف_هاندل_ريكويست` | `filestack.utils.RequestsWrapper.handle_request` | دالة |
| `فيليستاك_وتيلس_فريد_يد` | `filestack.utils.unique_id` | دالة |
| `فيليستاك_يكسيبتيونس_فيليستاك_HTTP_خطأ` | `filestack.exceptions.FilestackHTTPError` | دالة |
| `فيليستاك_CFG_API_URL` | `filestack.CFG.API_URL` | ثابت |
| `فيليستاك_CFG_افتراضي_CHUNK_SIZE` | `filestack.CFG.DEFAULT_CHUNK_SIZE` | ثابت |
| `فيليستاك_CFG_افتراضي_وبلود_ميميتيب` | `filestack.CFG.DEFAULT_UPLOAD_MIMETYPE` | ثابت |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_CHUNK_SIZE` | `filestack.uploads.intelligent_ingestion.CHUNK_SIZE` | ثابت |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_MAX_DELAY` | `filestack.uploads.intelligent_ingestion.MAX_DELAY` | ثابت |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_MB` | `filestack.uploads.intelligent_ingestion.MB` | ثابت |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_MIN_CHUNK_SIZE` | `filestack.uploads.intelligent_ingestion.MIN_CHUNK_SIZE` | ثابت |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_NUM_ثريدس` | `filestack.uploads.intelligent_ingestion.NUM_THREADS` | ثابت |
| `فيليستاك_وبلودس_ينتيليجينت_ينجيستيون_افتراضي_PART_SIZE` | `filestack.uploads.intelligent_ingestion.DEFAULT_PART_SIZE` | ثابت |
