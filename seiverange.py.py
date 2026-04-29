a = 3000
for num in range(1,a+1):
    c=0
    rev=0
    t=num
    for i in range(1,t+1):
        if t%i==0:
            c+=1
    if c==2:
        while t > 0:
            rev=rev*10+(t%10)
            t //= 10
        if rev == num:
            print(num)
