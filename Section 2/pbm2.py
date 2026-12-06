n=int(input())
arr=list(map(int,input().split()))
absentees=[]
proxy=0
for i  in range(1,n+1):
  if i not in arr and i not in absentees:
    absentees.append(i)
if (len(absentees)>0 ):    
  print("Absent:",*absentees)
else:
  print('Absent: none')
l=len(set(arr))
a=len([i for i in arr if(i>n or i<1)])
print("Proxy:",n-l+a)
