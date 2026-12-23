import sys
def g6(n,E):
    bits=[]
    S=set(map(frozenset,E))
    for j in range(1,n):
        for i in range(j):
            bits.append(1 if frozenset((i,j)) in S else 0)
    while len(bits)%6: bits.append(0)
    return chr(63+n)+''.join(chr(63+int(''.join(map(str,bits[i:i+6])),2)) for i in range(0,len(bits),6))
def circ(N,S):
    S={x%N for x in S}|{(-x)%N for x in S}
    return [(i,j) for i in range(N) for j in range(i+1,N) if (j-i)%N in S]
q=37; QR={(x*x)%q for x in range(1,q)}
print('paley37', g6(37,circ(37,QR)))
print('circ33', g6(33,circ(33,[1,3,8,10,11,12,14])))
# K2 v C5: vertices 0,1 = K2; 2..6 = C5
E=[(0,1)]+[(a,b) for a in (0,1) for b in range(2,7)]+[(2+i,2+(i+1)%5) for i in range(5)]
print('K2vC5', g6(7,E))
print('K5', g6(5,[(i,j) for i in range(5) for j in range(i+1,5)]))
