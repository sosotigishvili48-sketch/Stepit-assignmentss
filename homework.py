def calculate_cart_total(discount_rate, *prices):
    total = sum(prices)
    discount = total * discount_rate / 100
    return float(total - discount)


print(calculate_cart_total(10, 100, 200, 300))

def filter_and_sort_products(**products):
    filtered = filter(lambda item: item[1] < 100, products.items())
    return sorted(filtered, key=lambda item: item[1])


print(filter_and_sort_products(laptop=2500, mouse=50))

from functools import reduce

names = ["Ana", "Nino", "Luka", "Giorgi", "Mariam"]
scores = [45, 82, 91, 38, 74]


def pair_students(names_list, scores_list):
    return list(zip(names_list, scores_list))


def get_passed_students(paired_data, passing_score=60):
    return list(filter(lambda student: student[1] >= passing_score, paired_data))


def calculate_average_of_passed(passed_students):
    grades = list(map(lambda student: student[1], passed_students))

    if not grades:
        return 0

    total = reduce(lambda a, b: a + b, grades)
    return total / len(grades)


paired_data = pair_students(names, scores)
passed_students = get_passed_students(paired_data)
average = calculate_average_of_passed(passed_students)

print("Students:", paired_data)
print("Passed:", passed_students)
print("Average:", average)