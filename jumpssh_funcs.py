"""مولّد تلقائياً — مكتبة jumpssh لـ APL.

مكتبة jumpssh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jumpssh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUMPSSH_FUNCS = {
    "جومبسش_استثناء_SSH_استثناء": "jumpssh.exception.SSHException",
    "جومبسش_استثناء_ريست_كلينت_خطأ": "jumpssh.exception.RestClientError",
    "جومبسش_استثناء_شغّل_كمد_خطأ": "jumpssh.exception.RunCmdError",
    "جومبسش_استثناء_كونيكتيون_خطأ": "jumpssh.exception.ConnectionError",
    "جومبسش_استثناء_مهلة_خطأ": "jumpssh.exception.TimeoutError",
    "جومبسش_ريستكلينت_HTTP_ريسبونس": "jumpssh.restclient.HTTPResponse",
    "جومبسش_ريستكلينت_HTTP_ريسبونس_تشيك_فور_سوكسيس": "jumpssh.restclient.HTTPResponse.check_for_success",
    "جومبسش_ريستكلينت_HTTP_ريسبونس_جسون": "jumpssh.restclient.HTTPResponse.json",
    "جومبسش_ريستكلينت_HTTP_ريسبونس_هل_فاليد_جسون_بودي": "jumpssh.restclient.HTTPResponse.is_valid_json_body",
    "جومبسش_ريستكلينت_ريست_سش_كلينت": "jumpssh.restclient.RestSshClient",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_احذف": "jumpssh.restclient.RestSshClient.delete",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_باتش": "jumpssh.restclient.RestSshClient.patch",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_بوت": "jumpssh.restclient.RestSshClient.put",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_بوست": "jumpssh.restclient.RestSshClient.post",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_جلب": "jumpssh.restclient.RestSshClient.get",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_خيارات": "jumpssh.restclient.RestSshClient.options",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_رأس": "jumpssh.restclient.RestSshClient.head",
    "جومبسش_ريستكلينت_ريست_سش_كلينت_ريكويست": "jumpssh.restclient.RestSshClient.request",
    "جومبسش_سيسيون_SSH_سيسيون": "jumpssh.session.SSHSession",
    "جومبسش_سيسيون_SSH_سيسيون_أغلق": "jumpssh.session.SSHSession.close",
    "جومبسش_سيسيون_SSH_سيسيون_افتح": "jumpssh.session.SSHSession.open",
    "جومبسش_سيسيون_SSH_سيسيون_بوت": "jumpssh.session.SSHSession.put",
    "جومبسش_سيسيون_SSH_سيسيون_جلب": "jumpssh.session.SSHSession.get",
    "جومبسش_سيسيون_SSH_سيسيون_جلب_ريموت_سيسيون": "jumpssh.session.SSHSession.get_remote_session",
    "جومبسش_سيسيون_SSH_سيسيون_جلب_سفتب_كلينت": "jumpssh.session.SSHSession.get_sftp_client",
    "جومبسش_سيسيون_SSH_سيسيون_جلب_كمد_اوتبوت": "jumpssh.session.SSHSession.get_cmd_output",
    "جومبسش_سيسيون_SSH_سيسيون_جلب_يكسيت_كود": "jumpssh.session.SSHSession.get_exit_code",
    "جومبسش_سيسيون_SSH_سيسيون_شغّل_كمد": "jumpssh.session.SSHSession.run_cmd",
    "جومبسش_سيسيون_SSH_سيسيون_ملف": "jumpssh.session.SSHSession.file",
    "جومبسش_سيسيون_SSH_سيسيون_هل_اكتيف": "jumpssh.session.SSHSession.is_active",
    "جومبسش_سيسيون_SSH_سيسيون_يكسيستس": "jumpssh.session.SSHSession.exists",
    "جومبسش_سيسيون_شغّل_SSH_كمد_نتيجة": "jumpssh.session.RunSSHCmdResult",
    "جومبسش_سيسيون_شغّل_كمد_نتيجة": "jumpssh.session.RunCmdResult",
    "جومبسش_وتيل_يد_جينيراتور": "jumpssh.util.id_generator",
    "جومبسش_وتيل_يس_نو_كويري": "jumpssh.util.yes_no_query",
}

JUMPSSH_CONSTS = {
    "جومبسش_ريستكلينت_ANSI_REGEX": "jumpssh.restclient.ANSI_REGEX",
    "جومبسش_سيسيون_SSH_PORT": "jumpssh.session.SSH_PORT",
    "جومبسش_وتيل_PY2": "jumpssh.util.PY2",
}

IMPORT_MODULES = ['jumpssh', 'jumpssh.exception', 'jumpssh.restclient', 'jumpssh.session', 'jumpssh.util']
IMPORT_CHECK = r"(?<![\w.])(?:jumpssh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUMPSSH_HELP = [
    "# jumpssh - مكتبة jumpssh للغة APL",
]

_JUMPSSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jumpssh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUMPSSH_CONSTS:
        return JUMPSSH_CONSTS[word]
    if word in JUMPSSH_FUNCS:
        return JUMPSSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUMPSSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUMPSSH_TOKEN.sub(_jumpssh_replace, text)
