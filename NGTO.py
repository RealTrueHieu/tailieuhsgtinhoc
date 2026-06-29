import math;
n = int(input())
d = 0
if n<2:
    print ("NO")
    else:
        for i in range (2, int(math.sqrt(n))+1):
                if n%i==0:
                            d=d+1
                                        print("NO") 
                                                    break
                                                        if d==0:
                                                                print ("YES")