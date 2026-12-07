# مكتبة doipclient للغة APL

مكتبة doipclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `doipclient`.

## التثبيت

```
عمار مكتبة تحميل doipclient
```

أو من داخل مشروعك:

```apl
استورد doipclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `doipclient`، فلازم تكون متسطبة:

```
pip install doipclient
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 74، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دويبكلينت_كلينت_بارسير` | `doipclient.client.Parser` | دالة |
| `دويبكلينت_كلينت_بارسير_اقرأ_ميساج` | `doipclient.client.Parser.read_message` | دالة |
| `دويبكلينت_كلينت_بارسير_بوش_بايتات` | `doipclient.client.Parser.push_bytes` | دالة |
| `دويبكلينت_كلينت_بارسير_ريسيت` | `doipclient.client.Parser.reset` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت` | `doipclient.client.DoIPClient` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_أغلق` | `doipclient.client.DoIPClient.close` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_اقرأ_دويب` | `doipclient.client.DoIPClient.read_doip` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_اويت_فيهيكل_اناونسيمينت` | `doipclient.client.DoIPClient.await_vehicle_announcement` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_جلب_ينتيتي` | `doipclient.client.DoIPClient.get_entity` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريسيف_دياجنوستيك` | `doipclient.client.DoIPClient.receive_diagnostic` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريكونيكت` | `doipclient.client.DoIPClient.reconnect` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_اكتيفاتيون` | `doipclient.client.DoIPClient.request_activation` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_اليف_تشيك` | `doipclient.client.DoIPClient.request_alive_check` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_دياجنوستيك_بوير_نمط` | `doipclient.client.DoIPClient.request_diagnostic_power_mode` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_فيهيكل_يدينتيفيكاتيون` | `doipclient.client.DoIPClient.request_vehicle_identification` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_ينتيتي_ستاتوس` | `doipclient.client.DoIPClient.request_entity_status` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_سيند_دويب` | `doipclient.client.DoIPClient.send_doip` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_سيند_دويب_ميساج` | `doipclient.client.DoIPClient.send_doip_message` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_سيند_دياجنوستيك` | `doipclient.client.DoIPClient.send_diagnostic` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_سيند_دياجنوستيك_إلى_ادريس` | `doipclient.client.DoIPClient.send_diagnostic_to_address` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_يمبتي_تكسكويوي` | `doipclient.client.DoIPClient.empty_txqueue` | دالة |
| `دويبكلينت_كلينت_دو_IP_كلينت_يمبتي_ركسكويوي` | `doipclient.client.DoIPClient.empty_rxqueue` | دالة |
| `دويبكلينت_ميساجيس_اليف_تشيك_ريسبونس` | `doipclient.messages.AliveCheckResponse` | دالة |
| `دويبكلينت_ميساجيس_اليف_تشيك_ريسبونس_باك` | `doipclient.messages.AliveCheckResponse.pack` | دالة |
| `دويبكلينت_ميساجيس_اليف_تشيك_ريسبونس_ونباك` | `doipclient.messages.AliveCheckResponse.unpack` | دالة |
| `دويبكلينت_ميساجيس_اليف_تشيك_ريكويست` | `doipclient.messages.AliveCheckRequest` | دالة |
| `دويبكلينت_ميساجيس_اليف_تشيك_ريكويست_باك` | `doipclient.messages.AliveCheckRequest.pack` | دالة |
| `دويبكلينت_ميساجيس_اليف_تشيك_ريكويست_ونباك` | `doipclient.messages.AliveCheckRequest.unpack` | دالة |
| `دويبكلينت_ميساجيس_جينيريك_دو_IP_نيجاتيف_اكنوليدج` | `doipclient.messages.GenericDoIPNegativeAcknowledge` | دالة |
| `دويبكلينت_ميساجيس_جينيريك_دو_IP_نيجاتيف_اكنوليدج_باك` | `doipclient.messages.GenericDoIPNegativeAcknowledge.pack` | دالة |
| `دويبكلينت_ميساجيس_جينيريك_دو_IP_نيجاتيف_اكنوليدج_ونباك` | `doipclient.messages.GenericDoIPNegativeAcknowledge.unpack` | دالة |
| `دويبكلينت_ميساجيس_دو_IP_ميساج` | `doipclient.messages.DoIPMessage` | دالة |
| `دويبكلينت_ميساجيس_دويب_ينتيتي_ستاتوس_ريكويست` | `doipclient.messages.DoipEntityStatusRequest` | دالة |
| `دويبكلينت_ميساجيس_دويب_ينتيتي_ستاتوس_ريكويست_باك` | `doipclient.messages.DoipEntityStatusRequest.pack` | دالة |
| `دويبكلينت_ميساجيس_دويب_ينتيتي_ستاتوس_ريكويست_ونباك` | `doipclient.messages.DoipEntityStatusRequest.unpack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريسبونس` | `doipclient.messages.DiagnosticPowerModeResponse` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريسبونس_باك` | `doipclient.messages.DiagnosticPowerModeResponse.pack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريسبونس_ونباك` | `doipclient.messages.DiagnosticPowerModeResponse.unpack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريكويست` | `doipclient.messages.DiagnosticPowerModeRequest` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريكويست_باك` | `doipclient.messages.DiagnosticPowerModeRequest.pack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريكويست_ونباك` | `doipclient.messages.DiagnosticPowerModeRequest.unpack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج` | `doipclient.messages.DiagnosticMessage` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_باك` | `doipclient.messages.DiagnosticMessage.pack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_بوسيتيف_اكنوليدجيمينت` | `doipclient.messages.DiagnosticMessagePositiveAcknowledgement` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_بوسيتيف_اكنوليدجيمينت_باك` | `doipclient.messages.DiagnosticMessagePositiveAcknowledgement.pack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_بوسيتيف_اكنوليدجيمينت_ونباك` | `doipclient.messages.DiagnosticMessagePositiveAcknowledgement.unpack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_نيجاتيف_اكنوليدجيمينت` | `doipclient.messages.DiagnosticMessageNegativeAcknowledgement` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_نيجاتيف_اكنوليدجيمينت_باك` | `doipclient.messages.DiagnosticMessageNegativeAcknowledgement.pack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_نيجاتيف_اكنوليدجيمينت_ونباك` | `doipclient.messages.DiagnosticMessageNegativeAcknowledgement.unpack` | دالة |
| `دويبكلينت_ميساجيس_دياجنوستيك_ميساج_ونباك` | `doipclient.messages.DiagnosticMessage.unpack` | دالة |
| `دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريسبونس` | `doipclient.messages.RoutingActivationResponse` | دالة |
| `دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريسبونس_باك` | `doipclient.messages.RoutingActivationResponse.pack` | دالة |
| `دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريسبونس_ونباك` | `doipclient.messages.RoutingActivationResponse.unpack` | دالة |
| `دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريكويست` | `doipclient.messages.RoutingActivationRequest` | دالة |
| `دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريكويست_باك` | `doipclient.messages.RoutingActivationRequest.pack` | دالة |
| `دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريكويست_ونباك` | `doipclient.messages.RoutingActivationRequest.unpack` | دالة |
| `دويبكلينت_ميساجيس_ريسيرفيد_ميساج` | `doipclient.messages.ReservedMessage` | دالة |
| `دويبكلينت_ميساجيس_ريسيرفيد_ميساج_باك` | `doipclient.messages.ReservedMessage.pack` | دالة |
| `دويبكلينت_ميساجيس_ريسيرفيد_ميساج_ونباك` | `doipclient.messages.ReservedMessage.unpack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريسبونس` | `doipclient.messages.VehicleIdentificationResponse` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريسبونس_باك` | `doipclient.messages.VehicleIdentificationResponse.pack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريسبونس_ونباك` | `doipclient.messages.VehicleIdentificationResponse.unpack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست` | `doipclient.messages.VehicleIdentificationRequest` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_باك` | `doipclient.messages.VehicleIdentificationRequest.pack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ونباك` | `doipclient.messages.VehicleIdentificationRequest.unpack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_EID` | `doipclient.messages.VehicleIdentificationRequestWithEID` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_EID_باك` | `doipclient.messages.VehicleIdentificationRequestWithEID.pack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_EID_ونباك` | `doipclient.messages.VehicleIdentificationRequestWithEID.unpack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_VIN` | `doipclient.messages.VehicleIdentificationRequestWithVIN` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_VIN_باك` | `doipclient.messages.VehicleIdentificationRequestWithVIN.pack` | دالة |
| `دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_VIN_ونباك` | `doipclient.messages.VehicleIdentificationRequestWithVIN.unpack` | دالة |
| `دويبكلينت_ميساجيس_ينتيتي_ستاتوس_ريسبونس` | `doipclient.messages.EntityStatusResponse` | دالة |
| `دويبكلينت_ميساجيس_ينتيتي_ستاتوس_ريسبونس_باك` | `doipclient.messages.EntityStatusResponse.pack` | دالة |
| `دويبكلينت_ميساجيس_ينتيتي_ستاتوس_ريسبونس_ونباك` | `doipclient.messages.EntityStatusResponse.unpack` | دالة |
| `دويبكلينت_كلينت_A_DOIP_CTRL` | `doipclient.client.A_DOIP_CTRL` | ثابت |
| `دويبكلينت_كلينت_A_بروسيسينج_TIME` | `doipclient.client.A_PROCESSING_TIME` | ثابت |
| `دويبكلينت_كلينت_LINK_LOCAL_مولتيكاست_ادريس` | `doipclient.client.LINK_LOCAL_MULTICAST_ADDRESS` | ثابت |
| `دويبكلينت_كلينت_TCP_DATA_ونسيكوريد` | `doipclient.client.TCP_DATA_UNSECURED` | ثابت |
| `دويبكلينت_كلينت_UDP_ديسكوفيري` | `doipclient.client.UDP_DISCOVERY` | ثابت |
| `دويبكلينت_كونستانتس_A_DOIP_CTRL` | `doipclient.constants.A_DOIP_CTRL` | ثابت |
| `دويبكلينت_كونستانتس_A_DOIP_اكاونك_MAX_WAIT` | `doipclient.constants.A_DOIP_ACCOUNCE_MAX_WAIT` | ثابت |
| `دويبكلينت_كونستانتس_A_DOIP_اناونك_NUM` | `doipclient.constants.A_DOIP_ANNOUNCE_NUM` | ثابت |
| `دويبكلينت_كونستانتس_A_DOIP_اناونك_ينتيرفال` | `doipclient.constants.A_DOIP_ANNOUNCE_INTERVAL` | ثابت |
| `دويبكلينت_كونستانتس_A_DOIP_دياجنوستيك_ميساج` | `doipclient.constants.A_DOIP_DIAGNOSTIC_MESSAGE` | ثابت |
| `دويبكلينت_كونستانتس_A_بروسيسينج_TIME` | `doipclient.constants.A_PROCESSING_TIME` | ثابت |
| `دويبكلينت_كونستانتس_A_فيهيكل_ديسكوفيري_TIMER` | `doipclient.constants.A_VEHICLE_DISCOVERY_TIMER` | ثابت |
| `دويبكلينت_كونستانتس_LINK_LOCAL_مولتيكاست_ادريس` | `doipclient.constants.LINK_LOCAL_MULTICAST_ADDRESS` | ثابت |
| `دويبكلينت_كونستانتس_TCP_DATA_سيكوريد` | `doipclient.constants.TCP_DATA_SECURED` | ثابت |
| `دويبكلينت_كونستانتس_TCP_DATA_ونسيكوريد` | `doipclient.constants.TCP_DATA_UNSECURED` | ثابت |
| `دويبكلينت_كونستانتس_T_TCP_ALIVE_CHECK` | `doipclient.constants.T_TCP_ALIVE_CHECK` | ثابت |
| `دويبكلينت_كونستانتس_T_TCP_جينيرال_يناكتيفيتي` | `doipclient.constants.T_TCP_GENERAL_INACTIVITY` | ثابت |
| `دويبكلينت_كونستانتس_T_TCP_ينيتيال_يناكتيفيتي` | `doipclient.constants.T_TCP_INITIAL_INACTIVITY` | ثابت |
| `دويبكلينت_كونستانتس_UDP_ديسكوفيري` | `doipclient.constants.UDP_DISCOVERY` | ثابت |
