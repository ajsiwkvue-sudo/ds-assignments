# 문제 1 (10점)
# 문제 1번은 함수가 아닌, 변수만 선언해주시면 됩니다.
from enum import nonmember

print("1번 답안")
tmp = []
print(tmp)
# ------------------------------------------------
# 문제 2 (10점)
def data_type(value):
    if isinstance(value, str):
        return 'str'
    elif isinstance(value, int):
        return 'int'
    elif isinstance(value, float):
        return 'float'
    elif isinstance(value, tuple):
        return 'tuple'
    elif isinstance(value, dict):
        return 'dict'

print("2번 답안")
print(data_type(1))
# ------------------------------------------------
# 문제 3 (15점)
import math
def calc_tips(price, tip_rate=10):
    tip = price * (tip_rate * 0.01)
    total = price + tip
    total_ceil = math.ceil(total)
    print(f'전체 금액 : {total_ceil}달러 (팁{tip_rate}%)')

print("3번 답안")
print(calc_tips(100, 50))
# ------------------------------------------------
# 문제 4 (15점)
def search_target(sentence, target):
    sentence = sentence.lower().split()
    target_idx = []
    target_cnt = 0

    for i, w in enumerate(sentence):
        if w == target:
            target_cnt += 1
            target_idx.append(i)

    print(f'{target_cnt}{target_idx}')

print('4번 답안')
sentence = 'Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex.'
target = 'than'
search_target(sentence, target)
# ------------------------------------------------
# 문제 5 (25점)
def div_ab(a, b):
    try:
        a = int(a)
        b = int(b)

        total = a
        count = 0

        while total >= b:
            total -= b
            count += 1
        print(f'{a}나누기 {b}의 결과 : 몫{count}, 나머지{total}')

    except ValueError:
        print("정수가 아닙니다. 다시 입력해주시기 바랍니다.")

print('5번 답안')
a = 3
b = 2
div_ab(a, b)
# ------------------------------------------------
# 문제 6 (25점)
def hanoi_sol(n, start_point, end_point):
    via = None
    for ch in 'ABC':
        if ch != start_point and ch != end_point:
            via = ch
            break
    if n == 1:
        print(f'{start_point} -> {end_point}')
        return
    else:
        hanoi_sol(n - 1, start_point, via)
        print(f'{start_point} -> {end_point}')
        hanoi_sol(n - 1, via, end_point)

print('6번 답안')
print(hanoi_sol(3, 'A', 'B'))