
start ,end = map(int,input().split())
count = 0
for var in range(start,end+1):
    lucky = 1
    for v in str(var) :
        if v == "4" or v == "7" :
            continue
        else:
            lucky = 0
            break
    if( lucky == 1):
        print(var,end=" ")
        count+=1
if count == 0 :
    print("-1")