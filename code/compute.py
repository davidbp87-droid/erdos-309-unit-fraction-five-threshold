import json, os
from fractions import Fraction
W5=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,32,33,34,35,36,38,39,40,42,44,45,46,48,50,51,52,54,55,56,60,62,63,65,66,68,70,72,75,76,77,78,80,81,84,85,88,90,91,92,93,95,96,99,100,102,104,105,108,110,112,114,115,116,117,120,126,130,133,136,140,143,144,145,152,153,154,155,156,161,162,165,170,171,176,180,184]
W={1:[1],2:[1,2,3,6],
3:[1,2,3,4,5,6,8,9,10,15,18,20,24],
4:[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,22,24,26,27,28,30,33,35,36,40,42,45,48,52,54,56,60,63,65],
5:W5}
def factorize(n):
    r={};p=2
    while p*p<=n:
        while n%p==0:r[p]=r.get(p,0)+1;n//=p
        p+=1 if p==2 else 2
    if n>1:r[n]=r.get(n,0)+1
    return r
def forced_out(N):
    bad=[]
    for n in range(2,N+1):
        for p,e in factorize(n).items():
            q=p**e
            cnt=sum(1 for t in range(q,N+1,q) if (t//q)%p!=0)
            if cnt==1:bad.append(n);break
    return bad
def main():
    out={"witnesses":{}}
    for k,S in W.items():
        s=sum(Fraction(1,n) for n in S)
        assert s==k and len(set(S))==len(S), (k,s)
        out["witnesses"][str(k)]={"denominators":S,"max_denominator":max(S),"size":len(S),"sum":str(s)}
    bad=forced_out(94)
    rest=sum(Fraction(1,n) for n in range(1,95) if n not in bad)
    assert rest<5
    out["forced_out_94"]=bad
    out["reciprocal_sum_non_forced_94"]=str(rest)
    out["reciprocal_sum_non_forced_94_float"]=float(rest)
    out["conclusion"]="95 <= T_5 <= 184 and a(184) >= 5 (a counts positive integers)"
    os.makedirs("data",exist_ok=True)
    with open("data/witnesses.json","w") as f:json.dump(out,f,indent=2,sort_keys=True);f.write("\n")
    print("witness5 max",max(W5),"size",len(W5),"sum exactly 5")
    print("non-forced reciprocal sum at 94 =",float(rest),"< 5")
if __name__=="__main__":main()
