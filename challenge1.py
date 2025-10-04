#xep hang poker

from collections import Counter
def solution(cards):
    value_map = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8,
                 '9': 9, 'T': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14} 
    values = []
    suits = []
    for card in cards:
        v = card[0]
        s = card[1]
        values.append(value_map[v])
        suits.append(s)
    
    value_count = Counter(values)
    counts = sorted(value_count.values(), reverse=True)   
    is_flush = (len(set(suits)) == 1)
    sorted_vals = sorted(values)
    is_straight = False   
    if all(sorted_vals[i] + 1 == sorted_vals[i+1] for i in range(4)):
        is_straight = True
    if set(sorted_vals) == {14, 2, 3, 4, 5}:
        is_straight = True
    
    if is_flush and is_straight:
        return "Thung pha sanh"
    if 4 in counts:
        return "Tu quy"
    if 3 in counts and 2 in counts:
        return "Cu lu"
    if is_flush:
        return "Thung"
    if is_straight:
        return "Sanh"
    if 3 in counts:
        return "Sam"
    if counts.count(2) == 2:
        return "Thu"
    if 2 in counts:
        return "Doi"
    return "Mau thau"


cards = input().split()   
print(solution(cards))