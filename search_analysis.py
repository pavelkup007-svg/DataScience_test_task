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