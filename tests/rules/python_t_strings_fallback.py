from string.templatelib import Template

type Alias = int


def query(alias: str) -> Template:
    # ruleid: template-in-fallback-tstring
    return t"{Template(alias):sql}"
