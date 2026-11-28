def load[M: int](m: type[M]) -> M:
    return m

def g(x: str) -> object:
    return t"SELECT 1 FROM {x:ident} WHERE a = {x}"
