def cosvalue (list1, list2):
    if len(list1) != len(list2):
        return ValueError ('difference between the sizes of vectors')
    skalarvalue = sum(a * b for a,b in zip(list1,list2))
    dlinvector1 = sum(a**2 for a in list1) ** 0.5
    dlinvector2 = sum(b**2 for b in list2) ** 0.5
    if dlinvector1 == 0 or dlinvector2 == 0:
        return ('1 - distance between the zero vector')
    cosdistance = skalarvalue / (dlinvector1 * dlinvector2)
    return 1 - cosdistance
list1 = [1,2,3]
list2 = [2,9,3]
print(cosvalue(list1,list2))