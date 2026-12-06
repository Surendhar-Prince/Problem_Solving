innings=input('Enter scores :').split()
over=1
runs=0
wicket=0
total=0
legal_balls=0
for i in range(len(innings)):
  if innings[i]=='Wd' or innings[i]=='Nb':
    runs+=1
  elif(innings[i]=='W'):
    wicket+=1
    legal_balls+=1
  else:
    runs+=int(innings[i])
    legal_balls+=1

  if(legal_balls%6==0 and i!=0 and legal_balls!=0):
    total+=runs
    if(legal_balls==6):  
      print(f"Over {over}: {runs} runs, Score {total}/{wicket}")
    else:
      print(f"Over {over}: ({legal_balls} balls): {runs} runs, Score {total}/{wicket}")
    runs=0
    legal_balls=0
    over+=1
if(0<legal_balls<6):
     print(f"Over {over}: ({legal_balls} balls): {runs} runs, Score {total+runs}/{wicket}")