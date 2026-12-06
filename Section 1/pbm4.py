s=input().strip()
date=int(s[:2])
month=int(s[3:])
months={1:31,2:28,3:31,4:30,5:31,6:30,7:31,8:31,9:30,
        10:31,11:30,12:31}
week={1:'Thursday',2:'Friday',3:'Saturday',4:'Sunday',5:'Monday',
     6:'Tuesday',7:'Wednesday'}
if(date>32 or month>13):
  print("Invalid Date")
else:
  if(date<=months[month]):
    day=0
    for key,value in months.items():
      if(key<month):
        day+=value
    day+=date
    print(week[day%7],"Day",day,'Holiday' if week[day%7+1] in 'SaturdaySunday' else 'Working')
      
  else:
    print("Invalid Date")