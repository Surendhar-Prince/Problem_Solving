t=int(input())
for i in range(t):
  n=int(input())
  for i in range(n+1,1000000):
    if(str(i)==str(i)[::-1]):
      print(i,i-n)
      break
  if(n==999999):
    print('000000',1)