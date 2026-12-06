"""مولّد تلقائياً — مكتبة molecule_docker لـ APL.

مكتبة molecule_docker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molecule_docker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLECULE_DOCKER_FUNCS = {
    "موليكول_دوكير_دريفير_دوكير": "molecule_docker.driver.Docker",
    "موليكول_دوكير_دريفير_دوكير_انسيبل_كونيكتيون_خيارات": "molecule_docker.driver.Docker.ansible_connection_options",
    "موليكول_دوكير_دريفير_دوكير_ريسيت": "molecule_docker.driver.Docker.reset",
    "موليكول_دوكير_دريفير_دوكير_سانيتي_تشيكس": "molecule_docker.driver.Docker.sanity_checks",
    "موليكول_دوكير_دريفير_دوكير_لوجين_خيارات": "molecule_docker.driver.Docker.login_options",
}

MOLECULE_DOCKER_CONSTS = {
}

IMPORT_MODULES = ['molecule_docker', 'molecule_docker.driver']
IMPORT_CHECK = r"(?<![\w.])(?:molecule_docker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLECULE_DOCKER_HELP = [
    "# molecule_docker - مكتبة molecule_docker للغة APL",
]

_MOLECULE_DOCKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molecule_docker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLECULE_DOCKER_CONSTS:
        return MOLECULE_DOCKER_CONSTS[word]
    if word in MOLECULE_DOCKER_FUNCS:
        return MOLECULE_DOCKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLECULE_DOCKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLECULE_DOCKER_TOKEN.sub(_molecule_docker_replace, text)
