import random,sys
exec(open('gen.py').read().split("q=37")[0])
def dec(s):
    n=ord(s[0])-63; bits=''.join(format(ord(c)-63,'06b') for c in s[1:]); E=set();b=0
    for j in range(1,n):
        for i in range(j):
            if bits[b]=='1':E.add((i,j))
            b+=1
    return n,E
random.seed(int(sys.argv[3])); n,E=dec(sys.argv[1]); p,PE=dec(sys.argv[2])
f=random.sample(range(n),p); col=sys.argv[4]
for u,v in PE:
    e=tuple(sorted((f[u],f[v])))
    if col=='red': E.add(e)
    else: E.discard(e)
print(g6(n,E))
