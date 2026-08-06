
#binary search with bitmask


from math import log2

t = int(input())

for _ in range(t):
    n, w = map(int, input().split())
    widths = list(map(int, input().split()))
    
    counts = [0] * 20
    
    for width in widths:
        counts[int(log2(width))] += 1
    
    space = w
    height = 1
    
    for _ in range(n):
        largest = -1
        
        # Find the largest rectangle that fits in current space
        for size in range(19, -1, -1):
            if counts[size] > 0 and (1 << size) <= space:
                largest = size
                break
        
        # Nothing fits → open a new row
        if largest == -1:
            space = w
            height += 1
            
            for size in range(19, -1, -1):
                if counts[size] > 0 and (1 << size) <= space:
                    largest = size
                    break
        
        # Place the rectangle
        counts[largest] -= 1
        space -= (1 << largest)
    
    print(height)