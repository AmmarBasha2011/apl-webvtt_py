Last updated: 2026-12-04

# مكتبة webvtt_py للغة APL

مكتبة webvtt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `webvtt`.

## التثبيت

```
عمار مكتبة تحميل webvtt_py
```

أو من داخل مشروعك:

```apl
استورد webvtt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `webvtt`، فلازم تكون متسطبة:

```
pip install webvtt-py
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 84، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويبفت_سبف_SBV_كوي_بلوك` | `webvtt.sbv.SBVCueBlock` | دالة |
| `ويبفت_سبف_SBV_كوي_بلوك_فروم_أسطر` | `webvtt.sbv.SBVCueBlock.from_lines` | دالة |
| `ويبفت_سبف_SBV_كوي_بلوك_هل_فاليد` | `webvtt.sbv.SBVCueBlock.is_valid` | دالة |
| `ويبفت_سبف_اكتب` | `webvtt.sbv.write` | دالة |
| `ويبفت_سبف_بارس` | `webvtt.sbv.parse` | دالة |
| `ويبفت_سرت_SRT_كوي_بلوك` | `webvtt.srt.SRTCueBlock` | دالة |
| `ويبفت_سرت_SRT_كوي_بلوك_فروم_أسطر` | `webvtt.srt.SRTCueBlock.from_lines` | دالة |
| `ويبفت_سرت_SRT_كوي_بلوك_هل_فاليد` | `webvtt.srt.SRTCueBlock.is_valid` | دالة |
| `ويبفت_سرت_اكتب` | `webvtt.srt.write` | دالة |
| `ويبفت_سرت_بارس` | `webvtt.srt.parse` | دالة |
| `ويبفت_سرت_بارس_كابتيونس` | `webvtt.srt.parse_captions` | دالة |
| `ويبفت_سرت_هل_فاليد_كونتينت` | `webvtt.srt.is_valid_content` | دالة |
| `ويبفت_سيجمينتير_اكتب_سيجمينتس` | `webvtt.segmenter.write_segments` | دالة |
| `ويبفت_سيجمينتير_اكتب_مانيفيست` | `webvtt.segmenter.write_manifest` | دالة |
| `ويبفت_سيجمينتير_سيجمينت` | `webvtt.segmenter.segment` | دالة |
| `ويبفت_سيجمينتير_شريحة_سيجمينتس` | `webvtt.segmenter.slice_segments` | دالة |
| `ويبفت_فت_إلى_نص` | `webvtt.vtt.to_str` | دالة |
| `ويبفت_فت_اكتب` | `webvtt.vtt.write` | دالة |
| `ويبفت_فت_بارس` | `webvtt.vtt.parse` | دالة |
| `ويبفت_فت_بارس_عناصر` | `webvtt.vtt.parse_items` | دالة |
| `ويبفت_فت_بارس_عنصر` | `webvtt.vtt.parse_item` | دالة |
| `ويبفت_فت_بارسير_اوتبوت` | `webvtt.vtt.ParserOutput` | دالة |
| `ويبفت_فت_بارسير_اوتبوت_فروم_بيانات` | `webvtt.vtt.ParserOutput.from_data` | دالة |
| `ويبفت_فت_هل_فاليد_كونتينت` | `webvtt.vtt.is_valid_content` | دالة |
| `ويبفت_فت_ويب_VTT_ريجيون_بلوك` | `webvtt.vtt.WebVTTRegionBlock` | دالة |
| `ويبفت_فت_ويب_VTT_ريجيون_بلوك_فورمات_أسطر` | `webvtt.vtt.WebVTTRegionBlock.format_lines` | دالة |
| `ويبفت_فت_ويب_VTT_ريجيون_بلوك_هل_فاليد` | `webvtt.vtt.WebVTTRegionBlock.is_valid` | دالة |
| `ويبفت_فت_ويب_VTT_ستيل_بلوك` | `webvtt.vtt.WebVTTStyleBlock` | دالة |
| `ويبفت_فت_ويب_VTT_ستيل_بلوك_فروم_أسطر` | `webvtt.vtt.WebVTTStyleBlock.from_lines` | دالة |
| `ويبفت_فت_ويب_VTT_ستيل_بلوك_فورمات_أسطر` | `webvtt.vtt.WebVTTStyleBlock.format_lines` | دالة |
| `ويبفت_فت_ويب_VTT_ستيل_بلوك_هل_فاليد` | `webvtt.vtt.WebVTTStyleBlock.is_valid` | دالة |
| `ويبفت_فت_ويب_VTT_كومينت_بلوك` | `webvtt.vtt.WebVTTCommentBlock` | دالة |
| `ويبفت_فت_ويب_VTT_كومينت_بلوك_فروم_أسطر` | `webvtt.vtt.WebVTTCommentBlock.from_lines` | دالة |
| `ويبفت_فت_ويب_VTT_كومينت_بلوك_فورمات_أسطر` | `webvtt.vtt.WebVTTCommentBlock.format_lines` | دالة |
| `ويبفت_فت_ويب_VTT_كومينت_بلوك_هل_فاليد` | `webvtt.vtt.WebVTTCommentBlock.is_valid` | دالة |
| `ويبفت_فت_ويب_VTT_كوي_بلوك` | `webvtt.vtt.WebVTTCueBlock` | دالة |
| `ويبفت_فت_ويب_VTT_كوي_بلوك_فروم_أسطر` | `webvtt.vtt.WebVTTCueBlock.from_lines` | دالة |
| `ويبفت_فت_ويب_VTT_كوي_بلوك_فورمات_أسطر` | `webvtt.vtt.WebVTTCueBlock.format_lines` | دالة |
| `ويبفت_فت_ويب_VTT_كوي_بلوك_هل_فاليد` | `webvtt.vtt.WebVTTCueBlock.is_valid` | دالة |
| `ويبفت_كلي_مين` | `webvtt.cli.main` | دالة |
| `ويبفت_موديلس_بارس_يسوي` | `webvtt.models.ParseIssue` | دالة |
| `ويبفت_موديلس_تيميستامب` | `webvtt.models.Timestamp` | دالة |
| `ويبفت_موديلس_تيميستامب_إلى_صف` | `webvtt.models.Timestamp.to_tuple` | دالة |
| `ويبفت_موديلس_تيميستامب_فروم_ثوانٍ` | `webvtt.models.Timestamp.from_seconds` | دالة |
| `ويبفت_موديلس_تيميستامب_فروم_نص` | `webvtt.models.Timestamp.from_string` | دالة |
| `ويبفت_موديلس_تيميستامب_ين_ثوانٍ` | `webvtt.models.Timestamp.in_seconds` | دالة |
| `ويبفت_موديلس_تيميستامب_ين_ميليسيكوندس` | `webvtt.models.Timestamp.in_milliseconds` | دالة |
| `ويبفت_موديلس_ريجيون` | `webvtt.models.Region` | دالة |
| `ويبفت_موديلس_ريجيون_فروم_نص` | `webvtt.models.Region.from_string` | دالة |
| `ويبفت_موديلس_ستيل` | `webvtt.models.Style` | دالة |
| `ويبفت_موديلس_فاليداتيون_يسوي` | `webvtt.models.ValidationIssue` | دالة |
| `ويبفت_موديلس_كابتيون` | `webvtt.models.Caption` | دالة |
| `ويبفت_موديلس_كابتيون_انسخ` | `webvtt.models.Caption.copy` | دالة |
| `ويبفت_موديلس_كابتيون_شيفت` | `webvtt.models.Caption.shift` | دالة |
| `ويبفت_موديلس_كوي_سيتينجس` | `webvtt.models.CueSettings` | دالة |
| `ويبفت_موديلس_كوي_سيتينجس_فروم_نص` | `webvtt.models.CueSettings.from_string` | دالة |
| `ويبفت_وتيلس_تكرار_بلوكس_من_أسطر` | `webvtt.utils.iter_blocks_of_lines` | دالة |
| `ويبفت_وتيلس_ملف_غلاف` | `webvtt.utils.FileWrapper` | دالة |
| `ويبفت_وتيلس_ملف_غلاف_افتح` | `webvtt.utils.FileWrapper.open` | دالة |
| `ويبفت_وتيلس_ملف_غلاف_ديتيكت_بوم_ينكودينج` | `webvtt.utils.FileWrapper.detect_bom_encoding` | دالة |
| `ويبفت_ويبفت_ويب_VTT` | `webvtt.webvtt.WebVTT` | دالة |
| `ويبفت_ويبفت_ويب_VTT_إلى_نص` | `webvtt.webvtt.WebVTT.to_string` | دالة |
| `ويبفت_ويبفت_ويب_VTT_اقرأ` | `webvtt.webvtt.WebVTT.read` | دالة |
| `ويبفت_ويبفت_ويب_VTT_اقرأ_بوفير` | `webvtt.webvtt.WebVTT.read_buffer` | دالة |
| `ويبفت_ويبفت_ويب_VTT_اكتب` | `webvtt.webvtt.WebVTT.write` | دالة |
| `ويبفت_ويبفت_ويب_VTT_انسخ` | `webvtt.webvtt.WebVTT.copy` | دالة |
| `ويبفت_ويبفت_ويب_VTT_تزامن` | `webvtt.webvtt.WebVTT.sync` | دالة |
| `ويبفت_ويبفت_ويب_VTT_تشانج_فراميرات` | `webvtt.webvtt.WebVTT.change_framerate` | دالة |
| `ويبفت_ويبفت_ويب_VTT_تكرار_شريحة` | `webvtt.webvtt.WebVTT.iter_slice` | دالة |
| `ويبفت_ويبفت_ويب_VTT_رتّب` | `webvtt.webvtt.WebVTT.sort` | دالة |
| `ويبفت_ويبفت_ويب_VTT_ساف` | `webvtt.webvtt.WebVTT.save` | دالة |
| `ويبفت_ويبفت_ويب_VTT_ساف_اس_سبف` | `webvtt.webvtt.WebVTT.save_as_sbv` | دالة |
| `ويبفت_ويبفت_ويب_VTT_ساف_اس_سرت` | `webvtt.webvtt.WebVTT.save_as_srt` | دالة |
| `ويبفت_ويبفت_ويب_VTT_شيفت` | `webvtt.webvtt.WebVTT.shift` | دالة |
| `ويبفت_ويبفت_ويب_VTT_فاليدات` | `webvtt.webvtt.WebVTT.validate` | دالة |
| `ويبفت_ويبفت_ويب_VTT_فروم_بوفير` | `webvtt.webvtt.WebVTT.from_buffer` | دالة |
| `ويبفت_ويبفت_ويب_VTT_فروم_سبف` | `webvtt.webvtt.WebVTT.from_sbv` | دالة |
| `ويبفت_ويبفت_ويب_VTT_فروم_سرت` | `webvtt.webvtt.WebVTT.from_srt` | دالة |
| `ويبفت_ويبفت_ويب_VTT_فروم_نص` | `webvtt.webvtt.WebVTT.from_string` | دالة |
| `ويبفت_يرورس_مالفورميد_ريجيون_خطأ` | `webvtt.errors.MalformedRegionError` | دالة |
| `ويبفت_يرورس_مالفورميد_كابتيون_خطأ` | `webvtt.errors.MalformedCaptionError` | دالة |
| `ويبفت_يرورس_مالفورميد_ملف_خطأ` | `webvtt.errors.MalformedFileError` | دالة |
| `ويبفت_يرورس_ميسينج_فيلينام_خطأ` | `webvtt.errors.MissingFilenameError` | دالة |
| `ويبفت_يرورس_ويب_VTT_خطأ` | `webvtt.errors.WebVTTError` | دالة |
| `ويبفت_سيجمينتير_افتراضي_ثوانٍ` | `webvtt.segmenter.DEFAULT_SECONDS` | ثابت |
| `ويبفت_سيجمينتير_افتراضي_مبيجتس` | `webvtt.segmenter.DEFAULT_MPEGTS` | ثابت |
| `ويبفت_ويبفت_افتراضي_ينكودينج` | `webvtt.webvtt.DEFAULT_ENCODING` | ثابت |
