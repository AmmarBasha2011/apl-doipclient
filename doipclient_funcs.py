"""مولّد تلقائياً — مكتبة doipclient لـ APL.

مكتبة doipclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية doipclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOIPCLIENT_FUNCS = {
    "دويبكلينت_كلينت_بارسير": "doipclient.client.Parser",
    "دويبكلينت_كلينت_بارسير_اقرأ_ميساج": "doipclient.client.Parser.read_message",
    "دويبكلينت_كلينت_بارسير_بوش_بايتات": "doipclient.client.Parser.push_bytes",
    "دويبكلينت_كلينت_بارسير_ريسيت": "doipclient.client.Parser.reset",
    "دويبكلينت_كلينت_دو_IP_كلينت": "doipclient.client.DoIPClient",
    "دويبكلينت_كلينت_دو_IP_كلينت_أغلق": "doipclient.client.DoIPClient.close",
    "دويبكلينت_كلينت_دو_IP_كلينت_اقرأ_دويب": "doipclient.client.DoIPClient.read_doip",
    "دويبكلينت_كلينت_دو_IP_كلينت_اويت_فيهيكل_اناونسيمينت": "doipclient.client.DoIPClient.await_vehicle_announcement",
    "دويبكلينت_كلينت_دو_IP_كلينت_جلب_ينتيتي": "doipclient.client.DoIPClient.get_entity",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريسيف_دياجنوستيك": "doipclient.client.DoIPClient.receive_diagnostic",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريكونيكت": "doipclient.client.DoIPClient.reconnect",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_اكتيفاتيون": "doipclient.client.DoIPClient.request_activation",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_اليف_تشيك": "doipclient.client.DoIPClient.request_alive_check",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_دياجنوستيك_بوير_نمط": "doipclient.client.DoIPClient.request_diagnostic_power_mode",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_فيهيكل_يدينتيفيكاتيون": "doipclient.client.DoIPClient.request_vehicle_identification",
    "دويبكلينت_كلينت_دو_IP_كلينت_ريكويست_ينتيتي_ستاتوس": "doipclient.client.DoIPClient.request_entity_status",
    "دويبكلينت_كلينت_دو_IP_كلينت_سيند_دويب": "doipclient.client.DoIPClient.send_doip",
    "دويبكلينت_كلينت_دو_IP_كلينت_سيند_دويب_ميساج": "doipclient.client.DoIPClient.send_doip_message",
    "دويبكلينت_كلينت_دو_IP_كلينت_سيند_دياجنوستيك": "doipclient.client.DoIPClient.send_diagnostic",
    "دويبكلينت_كلينت_دو_IP_كلينت_سيند_دياجنوستيك_إلى_ادريس": "doipclient.client.DoIPClient.send_diagnostic_to_address",
    "دويبكلينت_كلينت_دو_IP_كلينت_يمبتي_تكسكويوي": "doipclient.client.DoIPClient.empty_txqueue",
    "دويبكلينت_كلينت_دو_IP_كلينت_يمبتي_ركسكويوي": "doipclient.client.DoIPClient.empty_rxqueue",
    "دويبكلينت_ميساجيس_اليف_تشيك_ريسبونس": "doipclient.messages.AliveCheckResponse",
    "دويبكلينت_ميساجيس_اليف_تشيك_ريسبونس_باك": "doipclient.messages.AliveCheckResponse.pack",
    "دويبكلينت_ميساجيس_اليف_تشيك_ريسبونس_ونباك": "doipclient.messages.AliveCheckResponse.unpack",
    "دويبكلينت_ميساجيس_اليف_تشيك_ريكويست": "doipclient.messages.AliveCheckRequest",
    "دويبكلينت_ميساجيس_اليف_تشيك_ريكويست_باك": "doipclient.messages.AliveCheckRequest.pack",
    "دويبكلينت_ميساجيس_اليف_تشيك_ريكويست_ونباك": "doipclient.messages.AliveCheckRequest.unpack",
    "دويبكلينت_ميساجيس_جينيريك_دو_IP_نيجاتيف_اكنوليدج": "doipclient.messages.GenericDoIPNegativeAcknowledge",
    "دويبكلينت_ميساجيس_جينيريك_دو_IP_نيجاتيف_اكنوليدج_باك": "doipclient.messages.GenericDoIPNegativeAcknowledge.pack",
    "دويبكلينت_ميساجيس_جينيريك_دو_IP_نيجاتيف_اكنوليدج_ونباك": "doipclient.messages.GenericDoIPNegativeAcknowledge.unpack",
    "دويبكلينت_ميساجيس_دو_IP_ميساج": "doipclient.messages.DoIPMessage",
    "دويبكلينت_ميساجيس_دويب_ينتيتي_ستاتوس_ريكويست": "doipclient.messages.DoipEntityStatusRequest",
    "دويبكلينت_ميساجيس_دويب_ينتيتي_ستاتوس_ريكويست_باك": "doipclient.messages.DoipEntityStatusRequest.pack",
    "دويبكلينت_ميساجيس_دويب_ينتيتي_ستاتوس_ريكويست_ونباك": "doipclient.messages.DoipEntityStatusRequest.unpack",
    "دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريسبونس": "doipclient.messages.DiagnosticPowerModeResponse",
    "دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريسبونس_باك": "doipclient.messages.DiagnosticPowerModeResponse.pack",
    "دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريسبونس_ونباك": "doipclient.messages.DiagnosticPowerModeResponse.unpack",
    "دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريكويست": "doipclient.messages.DiagnosticPowerModeRequest",
    "دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريكويست_باك": "doipclient.messages.DiagnosticPowerModeRequest.pack",
    "دويبكلينت_ميساجيس_دياجنوستيك_بوير_نمط_ريكويست_ونباك": "doipclient.messages.DiagnosticPowerModeRequest.unpack",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج": "doipclient.messages.DiagnosticMessage",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_باك": "doipclient.messages.DiagnosticMessage.pack",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_بوسيتيف_اكنوليدجيمينت": "doipclient.messages.DiagnosticMessagePositiveAcknowledgement",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_بوسيتيف_اكنوليدجيمينت_باك": "doipclient.messages.DiagnosticMessagePositiveAcknowledgement.pack",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_بوسيتيف_اكنوليدجيمينت_ونباك": "doipclient.messages.DiagnosticMessagePositiveAcknowledgement.unpack",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_نيجاتيف_اكنوليدجيمينت": "doipclient.messages.DiagnosticMessageNegativeAcknowledgement",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_نيجاتيف_اكنوليدجيمينت_باك": "doipclient.messages.DiagnosticMessageNegativeAcknowledgement.pack",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_نيجاتيف_اكنوليدجيمينت_ونباك": "doipclient.messages.DiagnosticMessageNegativeAcknowledgement.unpack",
    "دويبكلينت_ميساجيس_دياجنوستيك_ميساج_ونباك": "doipclient.messages.DiagnosticMessage.unpack",
    "دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريسبونس": "doipclient.messages.RoutingActivationResponse",
    "دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريسبونس_باك": "doipclient.messages.RoutingActivationResponse.pack",
    "دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريسبونس_ونباك": "doipclient.messages.RoutingActivationResponse.unpack",
    "دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريكويست": "doipclient.messages.RoutingActivationRequest",
    "دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريكويست_باك": "doipclient.messages.RoutingActivationRequest.pack",
    "دويبكلينت_ميساجيس_راوتينج_اكتيفاتيون_ريكويست_ونباك": "doipclient.messages.RoutingActivationRequest.unpack",
    "دويبكلينت_ميساجيس_ريسيرفيد_ميساج": "doipclient.messages.ReservedMessage",
    "دويبكلينت_ميساجيس_ريسيرفيد_ميساج_باك": "doipclient.messages.ReservedMessage.pack",
    "دويبكلينت_ميساجيس_ريسيرفيد_ميساج_ونباك": "doipclient.messages.ReservedMessage.unpack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريسبونس": "doipclient.messages.VehicleIdentificationResponse",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريسبونس_باك": "doipclient.messages.VehicleIdentificationResponse.pack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريسبونس_ونباك": "doipclient.messages.VehicleIdentificationResponse.unpack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست": "doipclient.messages.VehicleIdentificationRequest",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_باك": "doipclient.messages.VehicleIdentificationRequest.pack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ونباك": "doipclient.messages.VehicleIdentificationRequest.unpack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_EID": "doipclient.messages.VehicleIdentificationRequestWithEID",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_EID_باك": "doipclient.messages.VehicleIdentificationRequestWithEID.pack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_EID_ونباك": "doipclient.messages.VehicleIdentificationRequestWithEID.unpack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_VIN": "doipclient.messages.VehicleIdentificationRequestWithVIN",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_VIN_باك": "doipclient.messages.VehicleIdentificationRequestWithVIN.pack",
    "دويبكلينت_ميساجيس_فيهيكل_يدينتيفيكاتيون_ريكويست_ويث_VIN_ونباك": "doipclient.messages.VehicleIdentificationRequestWithVIN.unpack",
    "دويبكلينت_ميساجيس_ينتيتي_ستاتوس_ريسبونس": "doipclient.messages.EntityStatusResponse",
    "دويبكلينت_ميساجيس_ينتيتي_ستاتوس_ريسبونس_باك": "doipclient.messages.EntityStatusResponse.pack",
    "دويبكلينت_ميساجيس_ينتيتي_ستاتوس_ريسبونس_ونباك": "doipclient.messages.EntityStatusResponse.unpack",
}

DOIPCLIENT_CONSTS = {
    "دويبكلينت_كلينت_A_DOIP_CTRL": "doipclient.client.A_DOIP_CTRL",
    "دويبكلينت_كلينت_A_بروسيسينج_TIME": "doipclient.client.A_PROCESSING_TIME",
    "دويبكلينت_كلينت_LINK_LOCAL_مولتيكاست_ادريس": "doipclient.client.LINK_LOCAL_MULTICAST_ADDRESS",
    "دويبكلينت_كلينت_TCP_DATA_ونسيكوريد": "doipclient.client.TCP_DATA_UNSECURED",
    "دويبكلينت_كلينت_UDP_ديسكوفيري": "doipclient.client.UDP_DISCOVERY",
    "دويبكلينت_كونستانتس_A_DOIP_CTRL": "doipclient.constants.A_DOIP_CTRL",
    "دويبكلينت_كونستانتس_A_DOIP_اكاونك_MAX_WAIT": "doipclient.constants.A_DOIP_ACCOUNCE_MAX_WAIT",
    "دويبكلينت_كونستانتس_A_DOIP_اناونك_NUM": "doipclient.constants.A_DOIP_ANNOUNCE_NUM",
    "دويبكلينت_كونستانتس_A_DOIP_اناونك_ينتيرفال": "doipclient.constants.A_DOIP_ANNOUNCE_INTERVAL",
    "دويبكلينت_كونستانتس_A_DOIP_دياجنوستيك_ميساج": "doipclient.constants.A_DOIP_DIAGNOSTIC_MESSAGE",
    "دويبكلينت_كونستانتس_A_بروسيسينج_TIME": "doipclient.constants.A_PROCESSING_TIME",
    "دويبكلينت_كونستانتس_A_فيهيكل_ديسكوفيري_TIMER": "doipclient.constants.A_VEHICLE_DISCOVERY_TIMER",
    "دويبكلينت_كونستانتس_LINK_LOCAL_مولتيكاست_ادريس": "doipclient.constants.LINK_LOCAL_MULTICAST_ADDRESS",
    "دويبكلينت_كونستانتس_TCP_DATA_سيكوريد": "doipclient.constants.TCP_DATA_SECURED",
    "دويبكلينت_كونستانتس_TCP_DATA_ونسيكوريد": "doipclient.constants.TCP_DATA_UNSECURED",
    "دويبكلينت_كونستانتس_T_TCP_ALIVE_CHECK": "doipclient.constants.T_TCP_ALIVE_CHECK",
    "دويبكلينت_كونستانتس_T_TCP_جينيرال_يناكتيفيتي": "doipclient.constants.T_TCP_GENERAL_INACTIVITY",
    "دويبكلينت_كونستانتس_T_TCP_ينيتيال_يناكتيفيتي": "doipclient.constants.T_TCP_INITIAL_INACTIVITY",
    "دويبكلينت_كونستانتس_UDP_ديسكوفيري": "doipclient.constants.UDP_DISCOVERY",
}

IMPORT_MODULES = ['doipclient', 'doipclient.client', 'doipclient.constants', 'doipclient.messages']
IMPORT_CHECK = r"(?<![\w.])(?:doipclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOIPCLIENT_HELP = [
    "# doipclient - مكتبة doipclient للغة APL",
]

_DOIPCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _doipclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOIPCLIENT_CONSTS:
        return DOIPCLIENT_CONSTS[word]
    if word in DOIPCLIENT_FUNCS:
        return DOIPCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOIPCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOIPCLIENT_TOKEN.sub(_doipclient_replace, text)
