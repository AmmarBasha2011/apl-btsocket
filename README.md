# مكتبة btsocket للغة APL

مكتبة btsocket للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `btsocket`.

## التثبيت

```
عمار مكتبة تحميل btsocket
```

أو من داخل مشروعك:

```apl
استورد btsocket
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `btsocket`، فلازم تكون متسطبة:

```
pip install btsocket
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 72، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بتسوكيت_بتمجمت_بروتوكول_AD_نوع` | `btsocket.btmgmt_protocol.ADType` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_EIR_بيانات` | `btsocket.btmgmt_protocol.EIRData` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_EIR_بيانات_ديكود` | `btsocket.btmgmt_protocol.EIRData.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_EIR_بيانات_ينكود` | `btsocket.btmgmt_protocol.EIRData.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس` | `btsocket.btmgmt_protocol.Address` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس_ديكود` | `btsocket.btmgmt_protocol.Address.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع` | `btsocket.btmgmt_protocol.AddressType` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع_فيلد` | `btsocket.btmgmt_protocol.AddressTypeField` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع_فيلد_ديكود` | `btsocket.btmgmt_protocol.AddressTypeField.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس_نوع_فيلد_ينكود` | `btsocket.btmgmt_protocol.AddressTypeField.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ادريس_ينكود` | `btsocket.btmgmt_protocol.Address.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_اسم` | `btsocket.btmgmt_protocol.Name` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_اسم_ديكود` | `btsocket.btmgmt_protocol.Name.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_اسم_ينكود` | `btsocket.btmgmt_protocol.Name.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_بارام_طول` | `btsocket.btmgmt_protocol.ParamLen` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_بارام_طول_ديكود` | `btsocket.btmgmt_protocol.ParamLen.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_بارام_طول_ينكود` | `btsocket.btmgmt_protocol.ParamLen.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_باراميتير` | `btsocket.btmgmt_protocol.Parameter` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_باكيت` | `btsocket.btmgmt_protocol.Packet` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_باكيت_ديكود` | `btsocket.btmgmt_protocol.Packet.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_باكيت_ينكود` | `btsocket.btmgmt_protocol.Packet.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_بيانات_فيلد` | `btsocket.btmgmt_protocol.DataField` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_بيانات_فيلد_ديكود` | `btsocket.btmgmt_protocol.DataField.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_بيانات_فيلد_ينكود` | `btsocket.btmgmt_protocol.DataField.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_خطأ_كوديس` | `btsocket.btmgmt_protocol.ErrorCodes` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ريدير` | `btsocket.btmgmt_protocol.reader` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ريسبونس` | `btsocket.btmgmt_protocol.Response` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ستاتوس` | `btsocket.btmgmt_protocol.Status` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ستاتوس_ديكود` | `btsocket.btmgmt_protocol.Status.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_ستاتوس_ينكود` | `btsocket.btmgmt_protocol.Status.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_سوبورتيد_سيتينجس` | `btsocket.btmgmt_protocol.SupportedSettings` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_صحيح_UL` | `btsocket.btmgmt_protocol.IntUL` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_صحيح_UL_ديكود` | `btsocket.btmgmt_protocol.IntUL.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_صحيح_UL_ينكود` | `btsocket.btmgmt_protocol.IntUL.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كمد_كود` | `btsocket.btmgmt_protocol.CmdCode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كمد_كود_ديكود` | `btsocket.btmgmt_protocol.CmdCode.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كمد_كود_ينكود` | `btsocket.btmgmt_protocol.CmdCode.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كمد_هيدير` | `btsocket.btmgmt_protocol.CmdHeader` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كورينت_سيتينجس` | `btsocket.btmgmt_protocol.CurrentSettings` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كورينت_سيتينجس_ديكود` | `btsocket.btmgmt_protocol.CurrentSettings.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كورينت_سيتينجس_ينكود` | `btsocket.btmgmt_protocol.CurrentSettings.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كوماند` | `btsocket.btmgmt_protocol.Command` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كوماند_2` | `btsocket.btmgmt_protocol.command` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كوماندس` | `btsocket.btmgmt_protocol.Commands` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كونترولير` | `btsocket.btmgmt_protocol.Controller` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كونترولير_ديكود` | `btsocket.btmgmt_protocol.Controller.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_كونترولير_ينكود` | `btsocket.btmgmt_protocol.Controller.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_هيكس_نص` | `btsocket.btmgmt_protocol.HexStr` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_هيكس_نص_ديكود` | `btsocket.btmgmt_protocol.HexStr.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_هيكس_نص_ينكود` | `btsocket.btmgmt_protocol.HexStr.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_يفت_كود` | `btsocket.btmgmt_protocol.EvtCode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_يفت_كود_ديكود` | `btsocket.btmgmt_protocol.EvtCode.decode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_يفت_كود_ينكود` | `btsocket.btmgmt_protocol.EvtCode.encode` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_يفينت_هيدير` | `btsocket.btmgmt_protocol.EventHeader` | دالة |
| `بتسوكيت_بتمجمت_بروتوكول_يفينتس` | `btsocket.btmgmt_protocol.Events` | دالة |
| `بتسوكيت_بتمجمت_تزامن_سيند` | `btsocket.btmgmt_sync.send` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت` | `btsocket.btmgmt_callback.Mgmt` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_أضف_يفينت_رد_نداء` | `btsocket.btmgmt_callback.Mgmt.add_event_callback` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_أغلق` | `btsocket.btmgmt_callback.Mgmt.close` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_إيقاف` | `btsocket.btmgmt_callback.Mgmt.stop` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_بدء` | `btsocket.btmgmt_callback.Mgmt.start` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_ريدير` | `btsocket.btmgmt_callback.Mgmt.reader` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_سيند` | `btsocket.btmgmt_callback.Mgmt.send` | دالة |
| `بتسوكيت_بتمجمت_رد_نداء_مجمت_وريتير` | `btsocket.btmgmt_callback.Mgmt.writer` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_أغلق` | `btsocket.btmgmt_socket.close` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_افتح` | `btsocket.btmgmt_socket.open` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_بلويتوث_سوكيت_خطأ` | `btsocket.btmgmt_socket.BluetoothSocketError` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_بلويتوث_كوماند_خطأ` | `btsocket.btmgmt_socket.BluetoothCommandError` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_تيست_اسينسيو_وساج` | `btsocket.btmgmt_socket.test_asyncio_usage` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_سوكيت_ادر` | `btsocket.btmgmt_socket.SocketAddr` | دالة |
| `بتسوكيت_تولس_إنشاء_مودول_لوجير` | `btsocket.tools.create_module_logger` | دالة |
| `بتسوكيت_تولس_فورمات_بكت` | `btsocket.tools.format_pkt` | دالة |
| `بتسوكيت_بتمجمت_سوكيت_AF_بلويتوث` | `btsocket.btmgmt_socket.AF_BLUETOOTH` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_HCI_DEV_NONE` | `btsocket.btmgmt_socket.HCI_DEV_NONE` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_HCI_تشانيل_كونترول` | `btsocket.btmgmt_socket.HCI_CHANNEL_CONTROL` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_PF_بلويتوث` | `btsocket.btmgmt_socket.PF_BLUETOOTH` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_SOCK_RAW` | `btsocket.btmgmt_socket.SOCK_RAW` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_SOCK_كلويكسيك` | `btsocket.btmgmt_socket.SOCK_CLOEXEC` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_SOCK_نونبلوك` | `btsocket.btmgmt_socket.SOCK_NONBLOCK` | ثابت |
| `بتسوكيت_بتمجمت_سوكيت_بتبروتو_HCI` | `btsocket.btmgmt_socket.BTPROTO_HCI` | ثابت |
