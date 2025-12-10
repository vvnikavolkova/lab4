from itertools import combinations


BACKPACK_ROWS = 3
BACKPACK_COLS = 3
TOTAL_CAPACITY = BACKPACK_ROWS * BACKPACK_COLS 
START_POINTS = 15

ITEMS = {
    'r': {'size': 3, 'points': 25},
    'p': {'size': 2, 'points': 15},
    'a': {'size': 2, 'points': 15},
    'm': {'size': 2, 'points': 20},
    'i': {'size': 1, 'points': 5},   
    'k': {'size': 1, 'points': 15},
    'x': {'size': 3, 'points': 20},
    't': {'size': 1, 'points': 25},
    'f': {'size': 1, 'points': 15},
    'd': {'size': 1, 'points': 10},
    's': {'size': 2, 'points': 20},
    'c': {'size': 2, 'points': 20}
}


def solve():
    total_items_points = sum(i['points'] for i in ITEMS.values())

    inhaler_name = 'i'
    inhaler_size = ITEMS[inhaler_name]['size']
    inhaler_points = ITEMS[inhaler_name]['points']

    effective_capacity = TOTAL_CAPACITY - inhaler_size

    item_names = [name for name in ITEMS.keys() if name != inhaler_name]
    sizes = [ITEMS[item]['size'] for item in item_names]
    points = [ITEMS[item]['points'] for item in item_names]
    n = len(item_names)

    dp = [[0] * (effective_capacity + 1) for _ in range(n + 1)]
    selected = [[[] for _ in range(effective_capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, effective_capacity + 1):
            if sizes[i - 1] > w:
                dp[i][w] = dp[i - 1][w]
                selected[i][w] = selected[i - 1][w][:]
            else:
                without_item = dp[i - 1][w]
                with_item = dp[i - 1][w - sizes[i - 1]] + points[i - 1]

                if with_item > without_item:
                    dp[i][w] = with_item
                    selected[i][w] = selected[i - 1][w - sizes[i - 1]] + [item_names[i - 1]]
                else:
                    dp[i][w] = without_item
                    selected[i][w] = selected[i - 1][w][:]

    chosen_extra = selected[n][effective_capacity]
    extra_points_sum = dp[n][effective_capacity]

    chosen_items = [inhaler_name] + chosen_extra

    sum_taken_points = inhaler_points + extra_points_sum

    final_points = START_POINTS - total_items_points + 2 * sum_taken_points

    return chosen_items, final_points

def total_score(chosen_items_names, capacity, disease=None):
    total_size = sum(ITEMS[name]['size'] for name in chosen_items_names)
    if total_size > capacity:
        return False, None

    if disease == 'asthma' and 'i' not in chosen_items_names:
        return False, None

    total_items_points = sum(info['points'] for info in ITEMS.values())
    taken_points = sum(ITEMS[name]['points'] for name in chosen_items_names)
    score = START_POINTS - total_items_points + 2 * taken_points

    return score > 0, score

def find_all_combinations(capacity, disease=None):
    names = list(ITEMS.keys())
    good = []

    for r in range(1, len(names) + 1):
        for combo in combinations(names, r):
            ok, score = total_score(combo, capacity, disease)
            if ok:
                size = sum(ITEMS[n]['size'] for n in combo)
                good.append((combo, size, score))
    return good

chosen_items, final_points = solve()

print("Оптимальный набор:", chosen_items)
print("Итоговые очки выживания:", final_points)

inventory = []
for item in chosen_items:
    inventory.extend([item] * ITEMS[item]['size'])

if len(inventory) < TOTAL_CAPACITY:
    inventory.extend([' '] * (TOTAL_CAPACITY - len(inventory)))
elif len(inventory) > TOTAL_CAPACITY:
    inventory = inventory[:TOTAL_CAPACITY]

print("\nИнвентарь:")
for i in range(BACKPACK_ROWS):
    row = []
    for j in range(BACKPACK_COLS):
        cell = "[" + inventory[i * BACKPACK_COLS + j] + "]"
        row.append(cell)
    print(' '.join(row))

all_asthma = find_all_combinations(capacity=9, disease='asthma')
print(f"\nВсего комбинаций: {len(all_asthma)}")
for combo, size, score in all_asthma:
    print(f"{combo}, итоговый счёт: {score}")

# Допзадание:
all_7 = find_all_combinations(capacity=7, disease=None)
if all_7:
    print(f"\nДля допзадания найдено {len(all_7)} комбинаций с положительным счётом.")
    for combo, size, score in all_7:
        print(f"Вещи: {combo}, занято ячеек: {size}, итоговый счёт: {score}")
else:
    print("\nДля допзадания решений с положительным счётом НЕТ.")
