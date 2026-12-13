from bisect import *
from glob import *
def f(t,x):j=bisect_left(t,x);t[j:j+1]=[x]
s=glob('/input/*')[0];n=map(int,open(s).read().split());w=open('/output/'+s[7:-3]+'.out','w');N=next
for _ in range(N(n)):t=[];[f(t,N(n)) for _ in range(N(n))];print(len(t),file=w)
