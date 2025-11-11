
class fibbonaci:
    cnt1 = 0
    cnt2 = 0
    def __init__(self):
        "\t\t\t\t\Welcome to the fibonnaci series program!!!!\t\t\t\t\n\n"

    def recursive_fib(self,n):
        if(n<0):
            print("Invalid entry!!! Please try again")
            return -1
        elif(n==1 or n == 2):
            fibbonaci.cnt1 += 1
            return 1
        else:
            fibbonaci.cnt1 += 1
            return self.recursive_fib(n-1) + self.recursive_fib(n-2)
    
    def non_rec(self,n):
        if(n<0):
            print("Invalid entry!!! Please try again")
            return -1
        elif(n==1 or n ==2):
            fibbonaci.cnt2 += 1
            return 1
        else:
            a,b = 1,1
            i = 3
            while(i<=n):
                a,b= b,a+b
                i+= 1
                fibbonaci.cnt2 += 1
            return b
        


'''
n = int(input("Enter term number: "))
fib1 = fibbonaci()
print(fib1.recursive_fib(n))
print(fib1.cnt1)
fib2 = fibbonaci()
print(fib2.non_rec(n))
print(fib2.cnt2)
'''

def rec_fib(n:int):
    if(n<0):
        print("Invalid entry!!!! Try again")
        return -1,0
    if(n==0):
        return 0,0
    if(n==1 or n==2):
        return 1,1
    else:
        t1,cnt1 = rec_fib(n-1)
        t2,cnt2 = rec_fib(n-2)
        return t1+t2,cnt1+cnt2+1
    
def nr_fib(n:int):
    if(n<0):
        print("Invalid entry!!!! Try again")
        return -1,0
    if(n==0):
        return 0,1
    if(n==1 or n==2):
        return 1,1
    else:
        cnt = 0
        a,b = 1,1
        for i in range(2,n):
            cnt += 1
            a,b = b,a+b
        return b,cnt

print(rec_fib(7))
print(nr_fib(7))
