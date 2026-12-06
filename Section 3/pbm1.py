s=list(input().lower().strip().split())
menu=[['t','s','c','v','p'],['Tea','Samosa','Coffee','Vada','Puff'],[10,12,15,8,20]]
order={}
dummy=0
for i in s:
  if i in menu[0]:
    if i in order.keys():
      order[i]+=1
    else:
      order[i]=1
  else:
    dummy+=1
total=0
for i in range(len(menu[0])):
  if(menu[0][i] in order.keys() and order[menu[0][i]]>0):
    print(f"{menu[1][i]} x {order[menu[0][i]]} = {order[menu[0][i]]*menu[2][i]}")
    total+=order[menu[0][i]]*menu[2][i]

print("Invalid codes:",dummy)
print("Total:",total)
    
  