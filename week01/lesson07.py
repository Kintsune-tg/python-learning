# ===============================================================
# УРОК 7. Функции: повторение + print vs return, значения по умолчанию,
#         несколько return, функция вызывает функцию
# ===============================================================
# Сегодня 6 заданий (с этого урока всегда 6).
# Задания 1-3: повторение. Пиши САМ, не подглядывая в lesson06.py.
# Задания 4-6: новое. Сначала прочитай объяснение выше задания.
#
# Шаблон любой функции, который надо знать наизусть:
#   def имя(параметры):
#       <создать результат ДО цикла: 0, [] или {}>
#       for ... in параметр:
#           if условие:
#               <обновить результат>
#       return результат          # на уровне for, не внутри цикла

orders = [
    {"client": "Аня", "amount": 300},
    {"client": "Борис", "amount": 150},
    {"client": "Аня", "amount": 500},
    {"client": "Вера", "amount": 80},
    {"client": "Борис", "amount": 250},
]
numbers = [40, 15, 90, 7, 62]

# ---------------------------------------------------------------
# ЧАСТЬ 1. ПОВТОРЕНИЕ (пиши сам)
# ---------------------------------------------------------------

# ЗАДАНИЕ 1. Минимум без встроенной min()
# Напиши find_min(numbers): возвращает наименьшее число в списке.
# Подсказка: начни с первого элемента (numbers[0]), потом цикл и if.
# Проверка: find_min(numbers) -> 7
# (не называй переменную min: это имя встроенной функции)
def find_min(numbers1):
    smallest_count = numbers1[0]
    for x in numbers1:
        if x < smallest_count:
            smallest_count = x
    return smallest_count
print(find_min(numbers))
# ЗАДАНИЕ 2. Сумма по клиенту (список словарей)
# Напиши total_by_client(orders, name): возвращает сумму amount
# только по заказам клиента name.
# Проверка: total_by_client(orders, "Аня") -> 800
#           total_by_client(orders, "Борис") -> 400
#           total_by_client(orders, "Игорь") -> 0
def total_by_client(orders, name):
    total = 0
    for order_sum in orders:
        if order_sum["client"] == name:
            total = total + order_sum["amount"]
    return total

print(total_by_client(orders, "Аня"))
print(total_by_client(orders, "Борис"))
print(total_by_client(orders, "Игорь"))

# ЗАДАНИЕ 3. Фильтр списка словарей
# Напиши big_clients(orders, limit): возвращает СПИСОК имён клиентов
# (только имён, не целых заказов), у которых amount больше limit.
# Проверка: big_clients(orders, 200) -> ['Аня', 'Аня', 'Борис']
# (повтор Ани нормален, мы не убираем дубли)
def big_clients(order, limits):
    result = []
    for order_sum2 in order:
        if order_sum2["amount"] > limits:
            result.append(order_sum2["client"])

    return result

print(big_clients(orders, 200))

# ---------------------------------------------------------------
# ЧАСТЬ 2. print и return: самый частый вопрос про функции
# ---------------------------------------------------------------
# print показывает значение на экране. return отдаёт значение
# наружу, чтобы с ним можно было что-то делать дальше.

def double_return(x):
    return x * 2


def double_print(x):
    print(x * 2)          # просто показали, наружу ничего не отдали. Выдает 6.


a = double_return(3)
b = double_print(3)       # print сработает прямо при вызове
print(a) #А вывела 6 один раз, потому что обращается к double_return, она дает нам значение 6, а затем ее вывели с помощью Print(A)
print(b) #B отдает None, потому что функция PRINT не может дать нам число, соответственно дает нам ничего. Значит нет Return, значит возвращать None. далее выводят это через Print(B)
# Ответ:
# 6
# 6
# Функция без return отдаёт специальное значение None ("ничего").
# Поэтому b = None, и b + 1 дало бы ошибку TypeError.
# Правило: если результат нужен дальше в программе, нужен return.
# print внутри функции годится для показа, но не для расчётов.

# ЗАДАНИЕ 4. Предскажи до запуска (ничего не запускай, пока не напишешь)
# Что выведет каждая строка и в каком порядке? Запиши комментарием.
#
# def f(x):
#     return x + 1
#
# def g(x):
#     print(x + 1)
#
# r1 = f(10)
# r2 = g(10)
# print(r1)
# print(r2)
# print(r1 + 5)
#
# Мой ответ:
# 11 (" От print(x+1)" )
# 11 (От "r1 = f(10)")
# None (От "r2 = g(10)") ---Потому что в g там Print, а соответственно его использовать нельзя
# 16 (от "print(r1 + 5)")
# Затем ответь словами (комментарием): почему print(r2 + 5) дал бы ошибку?
# None + 5 = ошибка типов значений. None нельзя складывать.

# ---------------------------------------------------------------
# ЧАСТЬ 3. Значения по умолчанию
# ---------------------------------------------------------------
# Параметру можно задать значение, которое он получит, если его не передали:

def count_above(numbers, limit=100):
    count = 0
    for x in numbers:
        if x > limit:
            count = count + 1
    return count


print(count_above([50, 150, 200]))        # limit не передали -> 100 -> 2
print(count_above([50, 150, 200], 160))   # передали 160 -> 1
print(count_above(limit=40, numbers=[50, 150, 200]))   # по именам, порядок любой

# Правила:
# - Параметры со значением по умолчанию идут В КОНЦЕ (после обычных).
# - Передать по имени: limit=40. Так код читается лучше, особенно
#   когда параметров много. На собеседовании это называют "keyword arguments".

# ЗАДАНИЕ 5. Скидка с процентом по умолчанию
# Напиши discount(price, percent=10): возвращает цену после скидки.
# Формула: price - price * percent / 100
# Проверка: discount(200) -> 180.0
#           discount(200, 25) -> 150.0
#           discount(percent=50, price=80) -> 40.0
# Выведи все три через print.
def discount(price, percent=10):
    new_price = price - price * percent / 100
    return new_price

print(discount(200))
print(discount(200, 25))
print(discount(percent=50, price=80))



def discount_all(prices, percent=10):   
    result = []
    for price in prices:
        new_price = price - price * percent / 100
        result.append(new_price)
    return result

print(discount_all([200, 400]))


# ---------------------------------------------------------------
# ЧАСТЬ 4. Несколько return и функция вызывает функцию
# ---------------------------------------------------------------
# return можно писать несколько раз: функция закончится на первом сработавшем.
# Здесь return внутри if это НОРМАЛЬНО (в отличие от return внутри цикла
# при фильтре): мы специально хотим выйти сразу.

def get_average(numbers):
    if len(numbers) == 0:        # защита: на пустом списке делить на 0 нельзя
        return 0
    total = 0
    for x in numbers:
        total = total + x
    return total / len(numbers)


print(get_average([10, 20, 30]))   # 20.0
print(get_average([]))             # 0, а не ошибка ZeroDivisionError


def get_level(amount):
    if amount >= 500:
        return "gold"
    elif amount >= 200:
        return "silver"
    return "basic"                 # сюда дойдём, только если выше не вышли


print(get_level(600), get_level(250), get_level(10))

# Функция может вызывать другую функцию. Так большая задача
# собирается из маленьких проверенных кусочков:

def count_gold(orders):
    count = 0
    for order in orders:
        if get_level(order["amount"]) == "gold":
            count = count + 1
    return count


print(count_gold(orders))   # заказы от 500 и выше -> 1

# ЗАДАНИЕ 6. Две функции, одна вызывает другую
# а) Напиши is_even(n): возвращает True, если n чётное, иначе False.
#    Подсказка: n % 2 == 0 уже даёт True или False, if можно не писать.
#    Проверка: is_even(4) -> True, is_even(7) -> False
# б) Напиши evens(numbers): возвращает список только чётных чисел,
#    и ВНУТРИ обязательно используй is_even (не пиши n % 2 второй раз).
#    Проверка: evens([40, 15, 90, 7, 62]) -> [40, 90, 62]
# Выведи результаты через print.

def is_even(evens):
    return evens % 2 == 0

def get_chets(evens):
    chet_counts = []
    for chet in evens:
        if is_even(chet) == True:
            chet_counts.append(chet)
    return chet_counts

print(get_chets(numbers))

# ---------------------------------------------------------------
# БОНУС (по желанию, на собеседовании любят)
# ---------------------------------------------------------------
# Напиши count_words(text): возвращает словарь {слово: сколько раз встретилось}.
# Подсказка: text.split() превращает строку в список слов.
# Шаблон "подсчёт частот" из урока 4 (.get(слово, 0) + 1).
# Проверка: count_words("a b a c a b") -> {'a': 3, 'b': 2, 'c': 1}

orders = [{"client": "Анна", "amount": 100}, {"client": "Вера", "amount": 250}]

def get_orders(orders):
    x = []
    for order in orders:
        x.append(order["amount"])

    return x

print(get_orders(orders))
print(type(orders))
print(type(orders[0]))

stock = {"хлеб": 5, "молоко": 0}

print(stock["молоко"])

for name, qty in stock.items():
    print(name, qty)

print(stock["хлеб"])