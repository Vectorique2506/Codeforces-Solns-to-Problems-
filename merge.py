
#Sliding Windoe Problem
t=int(input())

for _ in range(t):
    n,m=map(int, input().split())
    a1=[int(e) for e in input().split()]
    b1=[int(e) for e in input().split()]
    

    if(n<m): # at all times
        print("NO")
        continue
    
    a1.sort()
    b1.sort()
    i=0
    possible=True
    
    for x in b1:
        while(i<n and a1[i]<x):
            i+=1
        if(i==n):
            possible=False
            break
        i+=1
    
    if(possible):
        print("YES")
    else:
        print("NO")
        
        
        


         
        
        
        
                
        
    
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    