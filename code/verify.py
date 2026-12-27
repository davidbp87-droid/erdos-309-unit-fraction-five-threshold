import json, math
from fractions import Fraction
def check_witness(S,k):
    if len(set(S))!=len(S) or any(n<1 for n in S):return False
    L=1
    for n in range(1,max(S)+1):L=L*n//math.gcd(L,n)
    return sum(L//n for n in S)==k*L
def forced_out2(N):
    bad=set()
    for n in range(2,N+1):
        m=n;d=2
        while d*d<=m:
            if m%d==0:
                e=0
                while m%d==0:m//=d;e+=1
                q=d**e
                if sum(1 for t in range(q,N+1,q) if (t//q)%d!=0)==1:bad.add(n)
            d+=1 if d==2 else 2
        if m>1 and sum(1 for t in range(m,N+1,m) if (t//m)%m!=0)==1:bad.add(n)
    return bad
def main():
    data=json.load(open("data/witnesses.json"))
    for k in range(1,6):
        S=data["witnesses"][str(k)]["denominators"]
        assert check_witness(S,k),k
    assert data["witnesses"]["5"]["max_denominator"]==184
    bad=forced_out2(94)
    assert sorted(bad)==data["forced_out_94"]
    rest=sum(Fraction(1,n) for n in range(1,95) if n not in bad)
    assert rest<5 and str(rest)==data["reciprocal_sum_non_forced_94"]
    # negative controls: mutated witnesses must be rejected
    S=data["witnesses"]["5"]["denominators"]
    assert not check_witness(S[:-1],5)
    assert not check_witness(S+[184],5)
    assert not check_witness([n if n!=184 else 183 for n in S],5)
    assert not check_witness(S,4)
    print("verify309 OK (lcm integer arithmetic, negative controls rejected)")
if __name__=="__main__":main()
