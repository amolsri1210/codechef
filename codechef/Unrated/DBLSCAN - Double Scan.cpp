# cook your dish here
import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    for _ in range(t):
        n = int(input_data[idx])
        x = int(input_data[idx + 1])
        idx += 2
        
        a = list(map(int, input_data[idx : idx + n]))
        idx += n
        
        extra = x - sum(a)
        
        if a.count(extra) == 1:
            print("YES")
        else:
            print("NO")

if __name__ == '__main__':
    solve()
