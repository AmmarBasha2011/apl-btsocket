"""مولّد تلقائياً — مكتبة btsocket لـ APL.

مكتبة btsocket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية btsocket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BTSOCKET_FUNCS = {
    "بتسوكيت_بتمجمت_بروتوكول_AD_نوع": "btsocket.btmgmt_protocol.ADType",
    "بتسوكيت_بتمجمت_بروتوكول_EIR_بيانات": "btsocket.btmgmt_protocol.EIRData",
    "بتسوكيت_بتمجمت_بروتوكول_EIR_بيانات_ديكود": "btsocket.btmgmt_protocol.EIRData.decode",
    "بتسوكيت_بتمجمت_بروتوكول_EIR_بيانات_ينكود": "btsocket.btmgmt_protocol.EIRData.encode",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس": "btsocket.btmgmt_protocol.Address",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس_ديكود": "btsocket.btmgmt_protocol.Address.decode",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع": "btsocket.btmgmt_protocol.AddressType",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع_فيلد": "btsocket.btmgmt_protocol.AddressTypeField",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع_فيلد_ديكود": "btsocket.btmgmt_protocol.AddressTypeField.decode",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع_فيلد_ينكود": "btsocket.btmgmt_protocol.AddressTypeField.encode",
    "بتسوكيت_بتمجمت_بروتوكول_ادريس_ينكود": "btsocket.btmgmt_protocol.Address.encode",
    "بتسوكيت_بتمجمت_بروتوكول_اسم": "btsocket.btmgmt_protocol.Name",
    "بتسوكيت_بتمجمت_بروتوكول_اسم_ديكود": "btsocket.btmgmt_protocol.Name.decode",
    "بتسوكيت_بتمجمت_بروتوكول_اسم_ينكود": "btsocket.btmgmt_protocol.Name.encode",
    "بتسوكيت_بتمجمت_بروتوكول_بارام_طول": "btsocket.btmgmt_protocol.ParamLen",
    "بتسوكيت_بتمجمت_بروتوكول_بارام_طول_ديكود": "btsocket.btmgmt_protocol.ParamLen.decode",
    "بتسوكيت_بتمجمت_بروتوكول_بارام_طول_ينكود": "btsocket.btmgmt_protocol.ParamLen.encode",
    "بتسوكيت_بتمجمت_بروتوكول_باراميتير": "btsocket.btmgmt_protocol.Parameter",
    "بتسوكيت_بتمجمت_بروتوكول_باكيت": "btsocket.btmgmt_protocol.Packet",
    "بتسوكيت_بتمجمت_بروتوكول_باكيت_ديكود": "btsocket.btmgmt_protocol.Packet.decode",
    "بتسوكيت_بتمجمت_بروتوكول_باكيت_ينكود": "btsocket.btmgmt_protocol.Packet.encode",
    "بتسوكيت_بتمجمت_بروتوكول_بيانات_فيلد": "btsocket.btmgmt_protocol.DataField",
    "بتسوكيت_بتمجمت_بروتوكول_بيانات_فيلد_ديكود": "btsocket.btmgmt_protocol.DataField.decode",
    "بتسوكيت_بتمجمت_بروتوكول_بيانات_فيلد_ينكود": "btsocket.btmgmt_protocol.DataField.encode",
    "بتسوكيت_بتمجمت_بروتوكول_خطأ_كوديس": "btsocket.btmgmt_protocol.ErrorCodes",
    "بتسوكيت_بتمجمت_بروتوكول_ريدير": "btsocket.btmgmt_protocol.reader",
    "بتسوكيت_بتمجمت_بروتوكول_ريسبونس": "btsocket.btmgmt_protocol.Response",
    "بتسوكيت_بتمجمت_بروتوكول_ستاتوس": "btsocket.btmgmt_protocol.Status",
    "بتسوكيت_بتمجمت_بروتوكول_ستاتوس_ديكود": "btsocket.btmgmt_protocol.Status.decode",
    "بتسوكيت_بتمجمت_بروتوكول_ستاتوس_ينكود": "btsocket.btmgmt_protocol.Status.encode",
    "بتسوكيت_بتمجمت_بروتوكول_سوبورتيد_سيتينجس": "btsocket.btmgmt_protocol.SupportedSettings",
    "بتسوكيت_بتمجمت_بروتوكول_صحيح_UL": "btsocket.btmgmt_protocol.IntUL",
    "بتسوكيت_بتمجمت_بروتوكول_صحيح_UL_ديكود": "btsocket.btmgmt_protocol.IntUL.decode",
    "بتسوكيت_بتمجمت_بروتوكول_صحيح_UL_ينكود": "btsocket.btmgmt_protocol.IntUL.encode",
    "بتسوكيت_بتمجمت_بروتوكول_كمد_كود": "btsocket.btmgmt_protocol.CmdCode",
    "بتسوكيت_بتمجمت_بروتوكول_كمد_كود_ديكود": "btsocket.btmgmt_protocol.CmdCode.decode",
    "بتسوكيت_بتمجمت_بروتوكول_كمد_كود_ينكود": "btsocket.btmgmt_protocol.CmdCode.encode",
    "بتسوكيت_بتمجمت_بروتوكول_كمد_هيدير": "btsocket.btmgmt_protocol.CmdHeader",
    "بتسوكيت_بتمجمت_بروتوكول_كورينت_سيتينجس": "btsocket.btmgmt_protocol.CurrentSettings",
    "بتسوكيت_بتمجمت_بروتوكول_كورينت_سيتينجس_ديكود": "btsocket.btmgmt_protocol.CurrentSettings.decode",
    "بتسوكيت_بتمجمت_بروتوكول_كورينت_سيتينجس_ينكود": "btsocket.btmgmt_protocol.CurrentSettings.encode",
    "بتسوكيت_بتمجمت_بروتوكول_كوماند": "btsocket.btmgmt_protocol.Command",
    "بتسوكيت_بتمجمت_بروتوكول_كوماند_2": "btsocket.btmgmt_protocol.command",
    "بتسوكيت_بتمجمت_بروتوكول_كوماندس": "btsocket.btmgmt_protocol.Commands",
    "بتسوكيت_بتمجمت_بروتوكول_كونترولير": "btsocket.btmgmt_protocol.Controller",
    "بتسوكيت_بتمجمت_بروتوكول_كونترولير_ديكود": "btsocket.btmgmt_protocol.Controller.decode",
    "بتسوكيت_بتمجمت_بروتوكول_كونترولير_ينكود": "btsocket.btmgmt_protocol.Controller.encode",
    "بتسوكيت_بتمجمت_بروتوكول_هيكس_نص": "btsocket.btmgmt_protocol.HexStr",
    "بتسوكيت_بتمجمت_بروتوكول_هيكس_نص_ديكود": "btsocket.btmgmt_protocol.HexStr.decode",
    "بتسوكيت_بتمجمت_بروتوكول_هيكس_نص_ينكود": "btsocket.btmgmt_protocol.HexStr.encode",
    "بتسوكيت_بتمجمت_بروتوكول_يفت_كود": "btsocket.btmgmt_protocol.EvtCode",
    "بتسوكيت_بتمجمت_بروتوكول_يفت_كود_ديكود": "btsocket.btmgmt_protocol.EvtCode.decode",
    "بتسوكيت_بتمجمت_بروتوكول_يفت_كود_ينكود": "btsocket.btmgmt_protocol.EvtCode.encode",
    "بتسوكيت_بتمجمت_بروتوكول_يفينت_هيدير": "btsocket.btmgmt_protocol.EventHeader",
    "بتسوكيت_بتمجمت_بروتوكول_يفينتس": "btsocket.btmgmt_protocol.Events",
    "بتسوكيت_بتمجمت_تزامن_سيند": "btsocket.btmgmt_sync.send",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت": "btsocket.btmgmt_callback.Mgmt",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_أضف_يفينت_رد_نداء": "btsocket.btmgmt_callback.Mgmt.add_event_callback",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_أغلق": "btsocket.btmgmt_callback.Mgmt.close",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_إيقاف": "btsocket.btmgmt_callback.Mgmt.stop",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_بدء": "btsocket.btmgmt_callback.Mgmt.start",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_ريدير": "btsocket.btmgmt_callback.Mgmt.reader",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_سيند": "btsocket.btmgmt_callback.Mgmt.send",
    "بتسوكيت_بتمجمت_رد_نداء_مجمت_وريتير": "btsocket.btmgmt_callback.Mgmt.writer",
    "بتسوكيت_بتمجمت_سوكيت_أغلق": "btsocket.btmgmt_socket.close",
    "بتسوكيت_بتمجمت_سوكيت_افتح": "btsocket.btmgmt_socket.open",
    "بتسوكيت_بتمجمت_سوكيت_بلويتوث_سوكيت_خطأ": "btsocket.btmgmt_socket.BluetoothSocketError",
    "بتسوكيت_بتمجمت_سوكيت_بلويتوث_كوماند_خطأ": "btsocket.btmgmt_socket.BluetoothCommandError",
    "بتسوكيت_بتمجمت_سوكيت_تيست_اسينسيو_وساج": "btsocket.btmgmt_socket.test_asyncio_usage",
    "بتسوكيت_بتمجمت_سوكيت_سوكيت_ادر": "btsocket.btmgmt_socket.SocketAddr",
    "بتسوكيت_تولس_إنشاء_مودول_لوجير": "btsocket.tools.create_module_logger",
    "بتسوكيت_تولس_فورمات_بكت": "btsocket.tools.format_pkt",
}

BTSOCKET_CONSTS = {
    "بتسوكيت_بتمجمت_سوكيت_AF_بلويتوث": "btsocket.btmgmt_socket.AF_BLUETOOTH",
    "بتسوكيت_بتمجمت_سوكيت_HCI_DEV_NONE": "btsocket.btmgmt_socket.HCI_DEV_NONE",
    "بتسوكيت_بتمجمت_سوكيت_HCI_تشانيل_كونترول": "btsocket.btmgmt_socket.HCI_CHANNEL_CONTROL",
    "بتسوكيت_بتمجمت_سوكيت_PF_بلويتوث": "btsocket.btmgmt_socket.PF_BLUETOOTH",
    "بتسوكيت_بتمجمت_سوكيت_SOCK_RAW": "btsocket.btmgmt_socket.SOCK_RAW",
    "بتسوكيت_بتمجمت_سوكيت_SOCK_كلويكسيك": "btsocket.btmgmt_socket.SOCK_CLOEXEC",
    "بتسوكيت_بتمجمت_سوكيت_SOCK_نونبلوك": "btsocket.btmgmt_socket.SOCK_NONBLOCK",
    "بتسوكيت_بتمجمت_سوكيت_بتبروتو_HCI": "btsocket.btmgmt_socket.BTPROTO_HCI",
}

IMPORT_MODULES = ['btsocket', 'btsocket.btmgmt_callback', 'btsocket.btmgmt_protocol', 'btsocket.btmgmt_socket', 'btsocket.btmgmt_sync', 'btsocket.tools']
IMPORT_CHECK = r"(?<![\w.])(?:btsocket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BTSOCKET_HELP = [
    "# btsocket - مكتبة btsocket للغة APL",
]

_BTSOCKET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _btsocket_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BTSOCKET_CONSTS:
        return BTSOCKET_CONSTS[word]
    if word in BTSOCKET_FUNCS:
        return BTSOCKET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BTSOCKET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BTSOCKET_TOKEN.sub(_btsocket_replace, text)
