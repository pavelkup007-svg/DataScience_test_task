from datetime import date
def somedate (date1, date2):
    difference = date2 - date1
    onlydays = difference.days #только дни
    return abs(onlydays)
date1 = date(2025,1,10)
date2 = date(2025,1,20)
print(somedate(date1,date2))