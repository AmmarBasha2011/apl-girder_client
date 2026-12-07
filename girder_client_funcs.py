"""مولّد تلقائياً — مكتبة girder_client لـ APL.

مكتبة girder_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية girder_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIRDER_CLIENT_FUNCS = {
    "جيردير_كلينت_اوثينتيكاتيون_خطأ": "girder_client.AuthenticationError",
    "جيردير_كلينت_جيردير_كلينت": "girder_client.GirderClient",
    "جيردير_كلينت_جيردير_كلينت_أضف_عنصر_وبلود_رد_نداء": "girder_client.GirderClient.addItemUploadCallback",
    "جيردير_كلينت_جيردير_كلينت_أضف_فولدير_وبلود_رد_نداء": "girder_client.GirderClient.addFolderUploadCallback",
    "جيردير_كلينت_جيردير_كلينت_أضف_ميتاداتا_إلى_عنصر": "girder_client.GirderClient.addMetadataToItem",
    "جيردير_كلينت_جيردير_كلينت_أضف_ميتاداتا_إلى_فولدير": "girder_client.GirderClient.addMetadataToFolder",
    "جيردير_كلينت_جيردير_كلينت_أضف_ميتاداتا_إلى_كوليكتيون": "girder_client.GirderClient.addMetadataToCollection",
    "جيردير_كلينت_جيردير_كلينت_إنشاء_ريساورك": "girder_client.GirderClient.createResource",
    "جيردير_كلينت_جيردير_كلينت_إنشاء_عنصر": "girder_client.GirderClient.createItem",
    "جيردير_كلينت_جيردير_كلينت_إنشاء_فولدير": "girder_client.GirderClient.createFolder",
    "جيردير_كلينت_جيردير_كلينت_إنشاء_كوليكتيون": "girder_client.GirderClient.createCollection",
    "جيردير_كلينت_جيردير_كلينت_إنشاء_وسير": "girder_client.GirderClient.createUser",
    "جيردير_كلينت_جيردير_كلينت_احذف": "girder_client.GirderClient.delete",
    "جيردير_كلينت_جيردير_كلينت_اوثينتيكات": "girder_client.GirderClient.authenticate",
    "جيردير_كلينت_جيردير_كلينت_باتش": "girder_client.GirderClient.patch",
    "جيردير_كلينت_جيردير_كلينت_بوت": "girder_client.GirderClient.put",
    "جيردير_كلينت_جيردير_كلينت_بوست": "girder_client.GirderClient.post",
    "جيردير_كلينت_جيردير_كلينت_ترانسفورم_فيلينام": "girder_client.GirderClient.transformFilename",
    "جيردير_كلينت_جيردير_كلينت_جلب": "girder_client.GirderClient.get",
    "جيردير_كلينت_جيردير_كلينت_جلب_افتراضي_بورت": "girder_client.GirderClient.getDefaultPort",
    "جيردير_كلينت_جيردير_كلينت_جلب_افتراضي_ستشيم": "girder_client.GirderClient.getDefaultScheme",
    "جيردير_كلينت_جيردير_كلينت_جلب_ريساورك": "girder_client.GirderClient.getResource",
    "جيردير_كلينت_جيردير_كلينت_جلب_سيرفير_API_ديسكريبتيون": "girder_client.GirderClient.getServerAPIDescription",
    "جيردير_كلينت_جيردير_كلينت_جلب_سيرفير_فيرسيون": "girder_client.GirderClient.getServerVersion",
    "جيردير_كلينت_جيردير_كلينت_جلب_عنصر": "girder_client.GirderClient.getItem",
    "جيردير_كلينت_جيردير_كلينت_جلب_فولدير": "girder_client.GirderClient.getFolder",
    "جيردير_كلينت_جيردير_كلينت_جلب_فولدير_اكسيس": "girder_client.GirderClient.getFolderAccess",
    "جيردير_كلينت_جيردير_كلينت_جلب_كوليكتيون": "girder_client.GirderClient.getCollection",
    "جيردير_كلينت_جيردير_كلينت_جلب_ملف": "girder_client.GirderClient.getFile",
    "جيردير_كلينت_جيردير_كلينت_جلب_وسير": "girder_client.GirderClient.getUser",
    "جيردير_كلينت_جيردير_كلينت_حمّل_لوكال_ميتاداتا": "girder_client.GirderClient.loadLocalMetadata",
    "جيردير_كلينت_جيردير_كلينت_حمّل_ور_إنشاء_عنصر": "girder_client.GirderClient.loadOrCreateItem",
    "جيردير_كلينت_جيردير_كلينت_حمّل_ور_إنشاء_فولدير": "girder_client.GirderClient.loadOrCreateFolder",
    "جيردير_كلينت_جيردير_كلينت_دونلود_ريساورك": "girder_client.GirderClient.downloadResource",
    "جيردير_كلينت_جيردير_كلينت_دونلود_عنصر": "girder_client.GirderClient.downloadItem",
    "جيردير_كلينت_جيردير_كلينت_دونلود_فولدير_ريكورسيف": "girder_client.GirderClient.downloadFolderRecursive",
    "جيردير_كلينت_جيردير_كلينت_دونلود_ملف": "girder_client.GirderClient.downloadFile",
    "جيردير_كلينت_جيردير_كلينت_دونلود_ملف_اس_مكرر": "girder_client.GirderClient.downloadFileAsIterator",
    "جيردير_كلينت_جيردير_كلينت_ريساورك_لوكوب": "girder_client.GirderClient.resourceLookup",
    "جيردير_كلينت_جيردير_كلينت_ساف_لوكال_ميتاداتا": "girder_client.GirderClient.saveLocalMetadata",
    "جيردير_كلينت_جيردير_كلينت_سيسيون": "girder_client.GirderClient.session",
    "جيردير_كلينت_جيردير_كلينت_سيند_ريست_ريكويست": "girder_client.GirderClient.sendRestRequest",
    "جيردير_كلينت_جيردير_كلينت_ضبط_توكين": "girder_client.GirderClient.setToken",
    "جيردير_كلينت_جيردير_كلينت_ضبط_ريساورك_تيميستامب": "girder_client.GirderClient.setResourceTimestamp",
    "جيردير_كلينت_جيردير_كلينت_ضبط_فولدير_اكسيس": "girder_client.GirderClient.setFolderAccess",
    "جيردير_كلينت_جيردير_كلينت_قائمة_ريساورك": "girder_client.GirderClient.listResource",
    "جيردير_كلينت_جيردير_كلينت_قائمة_عنصر": "girder_client.GirderClient.listItem",
    "جيردير_كلينت_جيردير_كلينت_قائمة_فولدير": "girder_client.GirderClient.listFolder",
    "جيردير_كلينت_جيردير_كلينت_قائمة_كوليكتيون": "girder_client.GirderClient.listCollection",
    "جيردير_كلينت_جيردير_كلينت_قائمة_ملف": "girder_client.GirderClient.listFile",
    "جيردير_كلينت_جيردير_كلينت_قائمة_وسير": "girder_client.GirderClient.listUser",
    "جيردير_كلينت_جيردير_كلينت_هل_ملف_كورينت": "girder_client.GirderClient.isFileCurrent",
    "جيردير_كلينت_جيردير_كلينت_وبلود": "girder_client.GirderClient.upload",
    "جيردير_كلينت_جيردير_كلينت_وبلود_تدفق_إلى_فولدير": "girder_client.GirderClient.uploadStreamToFolder",
    "جيردير_كلينت_جيردير_كلينت_وبلود_ملف": "girder_client.GirderClient.uploadFile",
    "جيردير_كلينت_جيردير_كلينت_وبلود_ملف_إلى_عنصر": "girder_client.GirderClient.uploadFileToItem",
    "جيردير_كلينت_جيردير_كلينت_وبلود_ملف_إلى_فولدير": "girder_client.GirderClient.uploadFileToFolder",
    "جيردير_كلينت_جيردير_كلينت_وبلود_ملف_كونتينتس": "girder_client.GirderClient.uploadFileContents",
    "جيردير_كلينت_جيردير_كلينت_ينهيريت_اكسيس_كونترول_ريكورسيف": "girder_client.GirderClient.inheritAccessControlRecursive",
    "جيردير_كلينت_كلي_جيردير_كلي": "girder_client.cli.GirderCli",
    "جيردير_كلينت_كلي_جيردير_كلي_سيند_ريست_ريكويست": "girder_client.cli.GirderCli.sendRestRequest",
    "جيردير_كلينت_هتب_خطأ": "girder_client.HttpError",
    "جيردير_كلينت_ينكوريكت_وبلود_طول_خطأ": "girder_client.IncorrectUploadLengthError",
    "جيردير_كلينت_ينكومبليت_ريسبونس_خطأ": "girder_client.IncompleteResponseError",
}

GIRDER_CLIENT_CONSTS = {
    "جيردير_كلينت_REQ_بوفير_SIZE": "girder_client.REQ_BUFFER_SIZE",
    "جيردير_كلينت_افتراضي_PAGE_LIMIT": "girder_client.DEFAULT_PAGE_LIMIT",
    "جيردير_كلينت_جيردير_كلينت_MAX_CHUNK_SIZE": "girder_client.GirderClient.MAX_CHUNK_SIZE",
    "جيردير_كلينت_جيردير_كلينت_افتراضي_API_ROOT": "girder_client.GirderClient.DEFAULT_API_ROOT",
    "جيردير_كلينت_جيردير_كلينت_افتراضي_HOST": "girder_client.GirderClient.DEFAULT_HOST",
    "جيردير_كلينت_جيردير_كلينت_افتراضي_HTTPS_PORT": "girder_client.GirderClient.DEFAULT_HTTPS_PORT",
    "جيردير_كلينت_جيردير_كلينت_افتراضي_HTTP_PORT": "girder_client.GirderClient.DEFAULT_HTTP_PORT",
    "جيردير_كلينت_جيردير_كلينت_افتراضي_لوكالهوست_PORT": "girder_client.GirderClient.DEFAULT_LOCALHOST_PORT",
}

IMPORT_MODULES = ['girder_client', 'girder_client.cli']
IMPORT_CHECK = r"(?<![\w.])(?:girder_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIRDER_CLIENT_HELP = [
    "# girder_client - مكتبة girder_client للغة APL",
]

_GIRDER_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _girder_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIRDER_CLIENT_CONSTS:
        return GIRDER_CLIENT_CONSTS[word]
    if word in GIRDER_CLIENT_FUNCS:
        return GIRDER_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIRDER_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIRDER_CLIENT_TOKEN.sub(_girder_client_replace, text)
