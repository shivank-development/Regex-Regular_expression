import random
def partition(start=0,stop=1,eps=5):
    d=stop-start
    vals=[start + d* random.random() for _ in range(2*eps)]
    vals=[start] + vals+[stop]
    vals.sort()
    return vals
p=partition()
intervals=[p[i:i+2] for i in range(len(p)-1)]
deltas=[x[1]-x[0] for x in intervals]
print(deltas)
print(sum(deltas))