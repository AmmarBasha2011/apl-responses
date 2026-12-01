# مكتبة responses للغة APL

محاكاة طلبات HTTP. كلمات عربية للغة APL تلف حزمة Python الحقيقية `responses`.

## التثبيت

```
عمار مكتبة تحميل responses
```

أو من داخل مشروعك:

```apl
استورد responses
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `responses`، فلازم تكون متسطبة:

```
pip install responses
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 57، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريسبونسز_أساس_ريسبونس` | `responses.BaseResponse` | دالة |
| `ريسبونسز_أساس_ريسبونس_جلب_ريسبونس` | `responses.BaseResponse.get_response` | دالة |
| `ريسبونسز_أساس_ريسبونس_جلب_هيديرس` | `responses.BaseResponse.get_headers` | دالة |
| `ريسبونسز_أساس_ريسبونس_مطابقات` | `responses.BaseResponse.matches` | دالة |
| `ريسبونسز_استدعاء` | `responses.Call` | دالة |
| `ريسبونسز_استدعاء_قائمة` | `responses.CallList` | دالة |
| `ريسبونسز_استدعاء_قائمة_أضف` | `responses.CallList.add` | دالة |
| `ريسبونسز_استدعاء_قائمة_أضف_استدعاء` | `responses.CallList.add_call` | دالة |
| `ريسبونسز_استدعاء_قائمة_ريسيت` | `responses.CallList.reset` | دالة |
| `ريسبونسز_باسثراوغ_ريسبونس` | `responses.PassthroughResponse` | دالة |
| `ريسبونسز_جسون_بارامس_ماتشير` | `responses.json_params_matcher` | دالة |
| `ريسبونسز_جلب_ورابيد` | `responses.get_wrapped` | دالة |
| `ريسبونسز_خطأ_منطقي` | `responses.FalseBool` | دالة |
| `ريسبونسز_رد_نداء_ريسبونس` | `responses.CallbackResponse` | دالة |
| `ريسبونسز_رد_نداء_ريسبونس_جلب_ريسبونس` | `responses.CallbackResponse.get_response` | دالة |
| `ريسبونسز_ريجيستريس_أول_طابق_ريجيستري` | `responses.registries.FirstMatchRegistry` | دالة |
| `ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_أضف` | `responses.registries.FirstMatchRegistry.add` | دالة |
| `ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_احذف` | `responses.registries.FirstMatchRegistry.remove` | دالة |
| `ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_جد` | `responses.registries.FirstMatchRegistry.find` | دالة |
| `ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_ريبلاك` | `responses.registries.FirstMatchRegistry.replace` | دالة |
| `ريسبونسز_ريجيستريس_أول_طابق_ريجيستري_ريسيت` | `responses.registries.FirstMatchRegistry.reset` | دالة |
| `ريسبونسز_ريجيستريس_ورديريد_ريجيستري` | `responses.registries.OrderedRegistry` | دالة |
| `ريسبونسز_ريجيستريس_ورديريد_ريجيستري_جد` | `responses.registries.OrderedRegistry.find` | دالة |
| `ريسبونسز_ريسبونس` | `responses.Response` | دالة |
| `ريسبونسز_ريسبونس_جلب_ريسبونس` | `responses.Response.get_response` | دالة |
| `ريسبونسز_ريكويستس_موك` | `responses.RequestsMock` | دالة |
| `ريسبونسز_ريكويستس_موك_أضف` | `responses.RequestsMock.add` | دالة |
| `ريسبونسز_ريكويستس_موك_أضف_باسثرو` | `responses.RequestsMock.add_passthru` | دالة |
| `ريسبونسز_ريكويستس_موك_أضف_رد_نداء` | `responses.RequestsMock.add_callback` | دالة |
| `ريسبونسز_ريكويستس_موك_إيقاف` | `responses.RequestsMock.stop` | دالة |
| `ريسبونسز_ريكويستس_موك_احذف` | `responses.RequestsMock.delete` | دالة |
| `ريسبونسز_ريكويستس_موك_احذف_2` | `responses.RequestsMock.remove` | دالة |
| `ريسبونسز_ريكويستس_موك_اسيرت_استدعاء_عدد` | `responses.RequestsMock.assert_call_count` | دالة |
| `ريسبونسز_ريكويستس_موك_باتش` | `responses.RequestsMock.patch` | دالة |
| `ريسبونسز_ريكويستس_موك_بدء` | `responses.RequestsMock.start` | دالة |
| `ريسبونسز_ريكويستس_موك_بوت` | `responses.RequestsMock.put` | دالة |
| `ريسبونسز_ريكويستس_موك_بوست` | `responses.RequestsMock.post` | دالة |
| `ريسبونسز_ريكويستس_موك_جلب` | `responses.RequestsMock.get` | دالة |
| `ريسبونسز_ريكويستس_موك_جلب_ريجيستري` | `responses.RequestsMock.get_registry` | دالة |
| `ريسبونسز_ريكويستس_موك_خيارات` | `responses.RequestsMock.options` | دالة |
| `ريسبونسز_ريكويستس_موك_رأس` | `responses.RequestsMock.head` | دالة |
| `ريسبونسز_ريكويستس_موك_ريبلاك` | `responses.RequestsMock.replace` | دالة |
| `ريسبونسز_ريكويستس_موك_ريجيستيريد` | `responses.RequestsMock.registered` | دالة |
| `ريسبونسز_ريكويستس_موك_ريسيت` | `responses.RequestsMock.reset` | دالة |
| `ريسبونسز_ريكويستس_موك_فعّل` | `responses.RequestsMock.activate` | دالة |
| `ريسبونسز_ريكويستس_موك_وبسيرت` | `responses.RequestsMock.upsert` | دالة |
| `ريسبونسز_ريكويستس_موك_ونباوند_عند_سيند` | `responses.RequestsMock.unbound_on_send` | دالة |
| `ريسبونسز_ماتشيرس_بودي_ماتشير` | `responses.matchers.body_matcher` | دالة |
| `ريسبونسز_ماتشيرس_جسون_بارامس_ماتشير` | `responses.matchers.json_params_matcher` | دالة |
| `ريسبونسز_ماتشيرس_ريكويست_كوارجس_ماتشير` | `responses.matchers.request_kwargs_matcher` | دالة |
| `ريسبونسز_ماتشيرس_فراجمينت_يدينتيفير_ماتشير` | `responses.matchers.fragment_identifier_matcher` | دالة |
| `ريسبونسز_ماتشيرس_كويري_بارام_ماتشير` | `responses.matchers.query_param_matcher` | دالة |
| `ريسبونسز_ماتشيرس_كويري_نص_ماتشير` | `responses.matchers.query_string_matcher` | دالة |
| `ريسبونسز_ماتشيرس_مولتيبارت_ماتشير` | `responses.matchers.multipart_matcher` | دالة |
| `ريسبونسز_ماتشيرس_هيدير_ماتشير` | `responses.matchers.header_matcher` | دالة |
| `ريسبونسز_ماتشيرس_ورلينكوديد_بارامس_ماتشير` | `responses.matchers.urlencoded_params_matcher` | دالة |
| `ريسبونسز_ورلينكوديد_بارامس_ماتشير` | `responses.urlencoded_params_matcher` | دالة |
| `ريسبونسز_GET` | `responses.GET` | ثابت |
| `ريسبونسز_HEAD` | `responses.HEAD` | ثابت |
| `ريسبونسز_PATCH` | `responses.PATCH` | ثابت |
| `ريسبونسز_POST` | `responses.POST` | ثابت |
| `ريسبونسز_PUT` | `responses.PUT` | ثابت |
| `ريسبونسز_TYPE_تشيكينج` | `responses.TYPE_CHECKING` | ثابت |
| `ريسبونسز_احذف` | `responses.DELETE` | ثابت |
| `ريسبونسز_خيارات` | `responses.OPTIONS` | ثابت |
| `ريسبونسز_ريجيستريس_TYPE_تشيكينج` | `responses.registries.TYPE_CHECKING` | ثابت |
| `ريسبونسز_ريكويستس_موك_GET` | `responses.RequestsMock.GET` | ثابت |
| `ريسبونسز_ريكويستس_موك_HEAD` | `responses.RequestsMock.HEAD` | ثابت |
| `ريسبونسز_ريكويستس_موك_PATCH` | `responses.RequestsMock.PATCH` | ثابت |
| `ريسبونسز_ريكويستس_موك_POST` | `responses.RequestsMock.POST` | ثابت |
| `ريسبونسز_ريكويستس_موك_PUT` | `responses.RequestsMock.PUT` | ثابت |
| `ريسبونسز_ريكويستس_موك_احذف_3` | `responses.RequestsMock.DELETE` | ثابت |
| `ريسبونسز_ريكويستس_موك_خيارات_2` | `responses.RequestsMock.OPTIONS` | ثابت |
