total=0
t=int(input())
for i in range(t):
  name,taken,returned=input().strip().split()
  taken=int(taken)
  returned=int(returned)
  days=returned-taken
  if(days<0):
    print(f'{name}:','Invalid')
  else:
    fine = min(2*min(7,max(0, days-14))+5*max(0, days-21),100)
    total+=fine
    print(f'{name}:',days,"days,",'fine',fine)
  if(i==t-1):
    print('Collected',total)