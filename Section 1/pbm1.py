weight=int(input())
n=int(input())
arr=list(map(int,input().split()))
total=0
for i in arr:
  if(total+i<=weight):
    total+=i
    n-=1
if(n>0):
  print(len(arr)-n,total,'WAITING',n)
else:
  print('ALL IN',total)