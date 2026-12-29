bolts = [1,3,2,5,4]
nutes = [5,2,3,4,1]

bolts.sort()
nutes.sort()

for i in range(len(bolts)):
    if bolts[i] == nutes[i]:
        print(f"Match found: {bolts[i]}, and {nutes[i]}.")
        
