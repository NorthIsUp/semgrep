from string.templatelib import Template

type Alias = int

def of_type_sql(alias: str, kind: str) -> Template:
    return t"{Template(alias):sql}.kind = {kind:literal}"

def chain(table: str, col: str) -> Template:
    head = t"c.deleted IS NULL"
    head += t" AND NOT EXISTS (SELECT 1 FROM {table:ident} n WHERE n.{col:ident} = c.id)"
    return head

def either(a: Template, b: Template) -> Template:
    return t"({a:sql} OR {b:sql})"
