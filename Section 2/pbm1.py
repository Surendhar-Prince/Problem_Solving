n=int(input())
arr=list(map(int,input().split()))
slow=0
peak=0
index=0
fast=0
for fast in range(1,n):
  if(arr[slow]<arr[fast]):
    continue
  else:
    if(peak<fast-slow):
      peak=fast-slow
      index=slow
    slow=fast
if(peak<fast-slow):
  peak=fast-slow+1
  index=slow    
print(max(peak,1) if n>0 else 0, index+1)