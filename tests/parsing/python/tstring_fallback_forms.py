type B = str
w = 8
x = "v"
a = t"plain"
b = T'single'
c = tr"\d {x}"
d = tR'\d {x}'
e = Tr"\d {x}"
f = TR'\d {x}'
g = rt"\w {x}"
h = rT'\w {x}'
i = Rt"\w {x}"
j = RT'\w {x}'
k = t"""triple
{x}"""
l = t'''triple single
{x}'''
m = t'{x!r} {x!s} {x!a}'
n = t"{x:>{w}}"
o = t"{x=}"
p = t"{{literal braces}} {x}"
q = t"a" t"b {x}"
r = t"{t'{x:q}':sql}"
