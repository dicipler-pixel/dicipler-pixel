# SCRIPT: band_capacity
# Kill separated short-rank bands as an aggregate-capacity witness if their combined slot count is smaller than demand.
from math import ceil
from jitter_certificate import flat
def floorB(k,G):
    n=k-1
    return max((( (t+1)*n-t*(t+1)//2 -t*G-1+1)//2,t) for t in range(n))
if __name__=='__main__':
    print('k G min_integer_jitter_width optimizing_rank_offset and ratio')
    for k in (9,65,257,1025,4097,16385,65537):
        G=flat(k)
        b,t=floorB(k,G)
        print(k,G,b,t,b/k)
