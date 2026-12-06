n=int(input())
arr=list(map(int,input().split()))
total=sum(arr)
req=total//n
cons=[]
if(total%n==0):
  add=0
  for i in arr:
    add+=i-req
    cons.append(abs(add))
  print(sum(cons))
else:
  print(-1)
  