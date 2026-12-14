# مكتبة jumpssh للغة APL

مكتبة jumpssh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jumpssh`.

## التثبيت

```
عمار مكتبة تحميل jumpssh
```

أو من داخل مشروعك:

```apl
استورد jumpssh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jumpssh`، فلازم تكون متسطبة:

```
pip install jumpssh
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 35، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جومبسش_استثناء_SSH_استثناء` | `jumpssh.exception.SSHException` | دالة |
| `جومبسش_استثناء_ريست_كلينت_خطأ` | `jumpssh.exception.RestClientError` | دالة |
| `جومبسش_استثناء_شغّل_كمد_خطأ` | `jumpssh.exception.RunCmdError` | دالة |
| `جومبسش_استثناء_كونيكتيون_خطأ` | `jumpssh.exception.ConnectionError` | دالة |
| `جومبسش_استثناء_مهلة_خطأ` | `jumpssh.exception.TimeoutError` | دالة |
| `جومبسش_ريستكلينت_HTTP_ريسبونس` | `jumpssh.restclient.HTTPResponse` | دالة |
| `جومبسش_ريستكلينت_HTTP_ريسبونس_تشيك_فور_سوكسيس` | `jumpssh.restclient.HTTPResponse.check_for_success` | دالة |
| `جومبسش_ريستكلينت_HTTP_ريسبونس_جسون` | `jumpssh.restclient.HTTPResponse.json` | دالة |
| `جومبسش_ريستكلينت_HTTP_ريسبونس_هل_فاليد_جسون_بودي` | `jumpssh.restclient.HTTPResponse.is_valid_json_body` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت` | `jumpssh.restclient.RestSshClient` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_احذف` | `jumpssh.restclient.RestSshClient.delete` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_باتش` | `jumpssh.restclient.RestSshClient.patch` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_بوت` | `jumpssh.restclient.RestSshClient.put` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_بوست` | `jumpssh.restclient.RestSshClient.post` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_جلب` | `jumpssh.restclient.RestSshClient.get` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_خيارات` | `jumpssh.restclient.RestSshClient.options` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_رأس` | `jumpssh.restclient.RestSshClient.head` | دالة |
| `جومبسش_ريستكلينت_ريست_سش_كلينت_ريكويست` | `jumpssh.restclient.RestSshClient.request` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون` | `jumpssh.session.SSHSession` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_أغلق` | `jumpssh.session.SSHSession.close` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_افتح` | `jumpssh.session.SSHSession.open` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_بوت` | `jumpssh.session.SSHSession.put` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_جلب` | `jumpssh.session.SSHSession.get` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_جلب_ريموت_سيسيون` | `jumpssh.session.SSHSession.get_remote_session` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_جلب_سفتب_كلينت` | `jumpssh.session.SSHSession.get_sftp_client` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_جلب_كمد_اوتبوت` | `jumpssh.session.SSHSession.get_cmd_output` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_جلب_يكسيت_كود` | `jumpssh.session.SSHSession.get_exit_code` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_شغّل_كمد` | `jumpssh.session.SSHSession.run_cmd` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_ملف` | `jumpssh.session.SSHSession.file` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_هل_اكتيف` | `jumpssh.session.SSHSession.is_active` | دالة |
| `جومبسش_سيسيون_SSH_سيسيون_يكسيستس` | `jumpssh.session.SSHSession.exists` | دالة |
| `جومبسش_سيسيون_شغّل_SSH_كمد_نتيجة` | `jumpssh.session.RunSSHCmdResult` | دالة |
| `جومبسش_سيسيون_شغّل_كمد_نتيجة` | `jumpssh.session.RunCmdResult` | دالة |
| `جومبسش_وتيل_يد_جينيراتور` | `jumpssh.util.id_generator` | دالة |
| `جومبسش_وتيل_يس_نو_كويري` | `jumpssh.util.yes_no_query` | دالة |
| `جومبسش_ريستكلينت_ANSI_REGEX` | `jumpssh.restclient.ANSI_REGEX` | ثابت |
| `جومبسش_سيسيون_SSH_PORT` | `jumpssh.session.SSH_PORT` | ثابت |
| `جومبسش_وتيل_PY2` | `jumpssh.util.PY2` | ثابت |
