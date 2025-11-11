'''
class solve:
    def frac_knap (self,capacity,weight:list,value:list):
        
        items = list(zip(weight,value))

        items.sort(key = lambda a:float(a[1])/float(a[0]), reverse = True)
        max_val = 0.0
        curr_weight = 0.0
        rem_weight = capacity
        n = len(items)

        for i in range(n):
            if(curr_weight + items[i][0] <= capacity):
                max_val += items[i][1]
                curr_weight += items[i][0]
                rem_weight = capacity-curr_weight
            else:
                max_val += (float(items[i][1])/float(items[i][0]))*rem_weight
                break
        
        print(F"Maximum profit/value is: {max_val}")
        return 0
    
obj = solve()
value = [120,60,100]
weight = [30,10,20]
capacity = 50
obj.frac_knap(capacity,weight,value)
'''

class solve:
    def frac_knap(self,capcity:int,weight:list,value:list):
        items = list(zip(weight,value))

        items.sort(key = lambda a:float(a[1])/float(a[0]),reverse = True)

        max_val = 0.0
        curr_weight = 0.0
        rem_weight = capacity
        for i in range(len(items)):
            if(curr_weight+items[i][0]<=capcity):
                max_val += items[i][1]
                curr_weight += items[i][0]
                rem_weight = capcity-curr_weight
            else:
                max_val += (float(items[i][1])/float(items[i][0]))*rem_weight
                break
        
        return max_val


obj = solve()
value = [120,60,100]
weight = [30,10,20]
capacity = 50
print(obj.frac_knap(capacity,weight,value))