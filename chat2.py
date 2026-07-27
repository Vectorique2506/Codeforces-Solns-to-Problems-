

def get(x):
    return x*(x+1)//2

t=int(input())
for _ in range(t):
    k, x = map(int, input().split())
    l,r=1,2*k-1
    res=2*k-1
    while(l<=r):
        mid=(l+r)//2
        if(mid>=k):
            over=(get(k)+get(k-1)-get(2*k-1-mid)>=x)
        else:
            over=(get(mid)>=x)
        
        if(over):
            res=mid
            r=mid-1
        else:
            l=mid+1
    print(res)
    
    