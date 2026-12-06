t=int(input())
topper=''
max=0
for i in range(t):
  name,*marks=input().split()
  marks=list(map(int,marks))
  failcnt=sum(x<35 for x in marks)
  total=sum(marks)
  if(failcnt==0):
    print(f'{name}: Total {total}, PASS')
  elif(failcnt==1 and min(marks)>=30):
    print(f'{name}: Total {total+35-min(marks)}, PASS (Grace)')
  else:
    print(f'{name}: Total {total}, FAIL')
  if(total>max and failcnt<2):
    topper=name
    max=total
print("Topper:",topper)
    