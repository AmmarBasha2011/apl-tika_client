Last updated: 2026-12-06

# مكتبة tika_client للغة APL

مكتبة tika_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tika_client`.

## التثبيت

```
عمار مكتبة تحميل tika_client
```

أو من داخل مشروعك:

```apl
استورد tika_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tika_client`، فلازم تكون متسطبة:

```
pip install tika-client
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس` | `tika_client.data_models.TikaResponse` | دالة |
| `تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_بارس_تاريخ_ووقت_نص` | `tika_client.data_models.TikaResponse.parse_datetime_string` | دالة |
| `تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_ريس_فور_بارس_ستاتوس` | `tika_client.data_models.TikaResponse.raise_for_parse_status` | دالة |
| `تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_قائمة` | `tika_client.data_models.TikaResponseList` | دالة |
| `تيكا_كلينت_بيانات_موديلس_تيكا_ريسبونس_قائمة_ريس_فور_بارس_ستاتوس` | `tika_client.data_models.TikaResponseList.raise_for_parse_status` | دالة |
| `تيكا_كلينت_بيانات_موديلس_تيكا_مفتاح` | `tika_client.data_models.TikaKey` | دالة |
| `تيكا_كلينت_بيانات_موديلس_دوبلين_كور_مفتاح` | `tika_client.data_models.DublinCoreKey` | دالة |
| `تيكا_كلينت_بيانات_موديلس_كسمب_مفتاح` | `tika_client.data_models.XmpKey` | دالة |
| `تيكا_كلينت_بيانات_موديلس_وثير_تيكا_مفاتيح` | `tika_client.data_models.OtherTikaKeys` | دالة |
| `تيكا_كلينت_كلينت_أساس_تيكا_كلينت` | `tika_client.client.BaseTikaClient` | دالة |
| `تيكا_كلينت_كلينت_اسينك_تيكا_كلينت` | `tika_client.client.AsyncTikaClient` | دالة |
| `تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_تيكا` | `tika_client.client.AsyncTikaClient.tika` | دالة |
| `تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_رميتا` | `tika_client.client.AsyncTikaClient.rmeta` | دالة |
| `تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_كلينت` | `tika_client.client.AsyncTikaClient.client` | دالة |
| `تيكا_كلينت_كلينت_اسينك_تيكا_كلينت_ميتاداتا` | `tika_client.client.AsyncTikaClient.metadata` | دالة |
| `تيكا_كلينت_كلينت_تيكا_كلينت` | `tika_client.client.TikaClient` | دالة |
| `تيكا_كلينت_كلينت_تيكا_كلينت_تيكا` | `tika_client.client.TikaClient.tika` | دالة |
| `تيكا_كلينت_كلينت_تيكا_كلينت_رميتا` | `tika_client.client.TikaClient.rmeta` | دالة |
| `تيكا_كلينت_كلينت_تيكا_كلينت_كلينت` | `tika_client.client.TikaClient.client` | دالة |
| `تيكا_كلينت_كلينت_تيكا_كلينت_ميتاداتا` | `tika_client.client.TikaClient.metadata` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_باد_ريكويست_خطأ` | `tika_client.exceptions.TikaBadRequestError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_بارتيال_بارس_خطأ` | `tika_client.exceptions.TikaPartialParseError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_بارس_خطأ` | `tika_client.exceptions.TikaParseError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_بارس_خطأ_جمّع` | `tika_client.exceptions.TikaParseErrorGroup` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_بارس_خطأ_جمّع_ديريف` | `tika_client.exceptions.TikaParseErrorGroup.derive` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_بيلود_تو_لارج_خطأ` | `tika_client.exceptions.TikaPayloadTooLargeError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_خطأ` | `tika_client.exceptions.TikaError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_ساتوراتيد_خطأ` | `tika_client.exceptions.TikaSaturatedError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_سيرفير_خطأ` | `tika_client.exceptions.TikaServerError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_كراش_خطأ` | `tika_client.exceptions.TikaCrashError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_كونتينير_بارس_خطأ` | `tika_client.exceptions.TikaContainerParseError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_مهلة_خطأ` | `tika_client.exceptions.TikaTimeoutError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_تيكا_يمبيديد_بارس_خطأ` | `tika_client.exceptions.TikaEmbeddedParseError` | دالة |
| `تيكا_كلينت_يكسيبتيونس_ريس_فور_تيكا_ستاتوس` | `tika_client.exceptions.raise_for_tika_status` | دالة |
| `تيكا_كلينت_يكسيبتيونس_هتب_ستاتوس_خطأ` | `tika_client.exceptions.HttpStatusError` | دالة |
| `تيكا_كلينت_كلينت_TYPE_تشيكينج` | `tika_client.client.TYPE_CHECKING` | ثابت |
| `تيكا_كلينت_يكسيبتيونس_TYPE_تشيكينج` | `tika_client.exceptions.TYPE_CHECKING` | ثابت |
