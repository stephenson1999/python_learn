class Item:
    def __init__(self,profit,weight):
        self.profit = profit
        self.weight = weight

def fractionknapsack(W,arr):
    arr.sort(key = lambda x: (x.profit/x.weight), reverse = True)
    finalValue=0.0
    for item in arr:
        if item.weight<=W:
            W-=item.weight
            finalValue+= item.profit
        else:
            finalValue+=item.profit*W/item.weight
            break
    return finalValue

if __name__=="__main__":
    W = 50
    arr=[Item(60,10),Item(100,20), Item(120,30)]
    max_value=fractionknapsack(W,arr)
    print(max_value)