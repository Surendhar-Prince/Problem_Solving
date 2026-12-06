s=input().strip()
buttons={2:'abc',3:'def',4:'ghi',5:'jkl',6:'mno',7:'pqrs',8:'tuv',9:'wxyz',0:' '}
arr=[1]
total=0
for i in s:
  for j in buttons.keys():
    if i in buttons[j]:
      temp=buttons[j].index(i)+1
      arr.append(int(str(j)*temp))
      total+=temp + ( 2 if str(j)==str(arr[-2])[0] else 0)
print(*arr[1:])
print(total)