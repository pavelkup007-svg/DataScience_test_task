inlist = [1,3,4,5,2,1,5,6,9,10,33,21,33,7]
outlist = []

def newlist (x):
    inlist = list(set(x))
    for i in inlist:
        if i % 2 == 0:
            outlist.append(i)
    outlist.sort(reverse=True)
    return outlist

print(newlist(inlist))









