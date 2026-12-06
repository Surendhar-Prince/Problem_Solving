n=int(input())
turn=int(input())
arr=input().lower().split()

for i in range(turn):
    player=(i%n)+1

    if len(arr[i])<3:
        print(f'Player {player} loses at turn {i+1}: TOO SHORT')
        break

    elif i>0 and arr[i-1][-1]!=arr[i][0]:
        print(f'Player {player} loses at turn {i+1}: WRONG START')
        break

    elif arr[i] in arr[:i]:
        print(f'Player {player} loses at turn {i+1}: REPEATED')
        break

else:
    print(f'No one lost. Longest word: {max(arr,key=len)}')