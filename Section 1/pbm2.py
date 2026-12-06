s=input().strip()
if '0' not in s:
  print("ALL LIT")
else:  
  l=0
  slow=0
  index=0
  for fast in range(len(s)):
    if(s[fast]=='0'):
      continue
    else:
      if(l<fast-slow-1):
        l=fast-slow-1
        index=slow+2
      slow=fast
  print(l,index)