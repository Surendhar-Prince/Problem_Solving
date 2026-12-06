x,y=map(int,input().split())
arr=list(map(int,input().split()))
a=0
dict={}
slow=0
for fast in range(x):
  if(a+arr[fast]<=10):
    a+=arr[slow]+arr[fast+1]
  else:
    dict[len(arr[slow:fast+1])]=arr[slow:fast+1]
    slow=fast

print(dict)
print(len(dict),max(dict.keys()))