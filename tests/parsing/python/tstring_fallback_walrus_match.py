def h(v: str) -> object:
    match o := v.upper():
        case "A":
            return t"{o!r}"
        case _:
            return t""
