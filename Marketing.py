from datetime import date
# inlist = [1,3,4,5,2,1,5,6,9,10,33,21,33,7]
# outlist = []
#
# def newlist (x):
#     inlist = list(set(x))
#     for i in inlist:
#         if i % 2 == 0:
#             outlist.append(i)
#     outlist.sort(reverse=True)
#     return outlist
#
# print(newlist(inlist))


# def cosvalue (list1, list2):
#     if len(list1) != len(list2):
#         return ValueError ('difference between the sizes of vectors')
#     skalarvalue = sum(a * b for a,b in zip(list1,list2))
#     dlinvector1 = sum(a**2 for a in list1) ** 0.5
#     dlinvector2 = sum(b**2 for b in list2) ** 0.5
#     if dlinvector1 == 0 or dlinvector2 == 0:
#         return ('1 - distance between the zero vector')
#     cosdistance = skalarvalue / (dlinvector1 * dlinvector2)
#     return 1 - cosdistance
# list1 = [1,2,3]
# list2 = [2,9,3]
# print(cosvalue(list1,list2))


# def somedate (date1, date2):
#     difference = date2 - date1
#     onlydays = difference.days #только дни
#     return abs(onlydays)
# date1 = date(2025,1,10)
# date2 = date(2025,1,20)
# print(somedate(date1,date2))


# class Node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None
#
# class Stack:
#     def __init__(self):
#         self.top = None
#         self._size = 0
#
#     def push(self, value):
#         new_node = Node(value)
#         new_node.next = self.top
#         self.top = new_node
#         self._size += 1
#
#     def pop(self):
#         if self.is_empty():
#             raise IndexError("Stack is empty")
#
#         value = self.top.value
#         self.top = self.top.next
#         self._size -= 1
#         return value
#
#     def peek(self):
#         if self.is_empty():
#             raise IndexError("Stack is empty")
#         return self.top.value
#
#     def is_empty(self):
#         return self.top is None
#
#
# stak = Stack()
#
# stak.push(1)
# stak.push(2)
# stak.push(3)
#
# print(stak.peek())
# print(stak.pop())
# print(stak.peek())
# print(stak.is_empty())
# print(stak.pop())
# print(stak.pop())
# print(stak.is_empty())

def analyze_search(search_queries):
    word_counts = []
    for query in search_queries:
        words = query.split()
        word_counts.append(len(words))


    count_distribution = {}
    for count in word_counts:
        count_distribution[count] = count_distribution.get(count, 0) + 1

    total_queries = len(search_queries)
    percentage_distribution = {}

    for count, freq in count_distribution.items():
        percentage = (freq / total_queries) * 100
        percentage_distribution[count] = percentage

    return percentage_distribution


def print_distribution(distribution):
    for count in sorted(distribution.keys()):
        percentage = distribution[count]

        if count == 1:
            word_form = "слово"
        elif 2 <= count <= 4:
            word_form = "слова"
        else:
            word_form = "слов"

        print(f"{count} {word_form} : {percentage:.0f}%")



search_queries = [
    "watch new movies", "coffee near me", "how to find the determinant", "python",
    "data science jobs in UK", "courses for data science", "taxi", "google",
    "yandex", "bing", "foreign exchange rates USD/BYN",
    "Netflix movies watch online free", "Statistics courses online from top universities"
]

distribution = analyze_search(search_queries)
print_distribution(distribution)






