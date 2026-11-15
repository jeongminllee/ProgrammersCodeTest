"""
순서 i 가 난이도, 걸리는 시간 이고
diffs[0] = 1

1 + 5 + 3 / 3 = 3
0 2 
1 (2 + 4) * 2 + 4 = 6 * 2 + 4 = 16
2 7
= 25 < limit  

0 2
1 (4 + 2) * 4 + 4 = 6 * 4 + 4 = 28
2 (7 + 4) * 2 + 7 = 22 + 7 = 29
2 + 28 + 29 = 59 > limit

total_times = diff[0] + for i range(1, len(diffs)) (times[i] + times[i-1]) * (diff[i] - result)

total_times <= limit


=> 
1 + 4 + 4 + 2 / 4 = 11 / 4 = 2.75 = 3
0 6
1 (3 + 6) * 1 + 3 = 9 + 3 = 12
2 (3 + 8) * 1 + 8 = 11 + 8 = 19
3 2
6 + 12 + 19 + 2 = 39

2
0 6
1 (3 + 6) * 2 + 3 = 18 + 3 = 21
2 (3 + 8) * 2 + 8 = 22 + 8 = 30
3 2
6 + 21 + 30 + 2 = 59
==> 2
무조건 1로 두고 시작을 한다 일단은. 
그리고 음 
"""

def solution(diffs, times, limit):
    answer = 10**5 + 1  # max + 1
    
    left, right = 1, max(diffs)
    
    total_times = 10**15 + 1
    
    while left < right : 
        mid = (left + right) // 2
        total_times = times[0]
        for i in range(1, len(diffs)) :
            if diffs[i] > mid :
                total_times += ((times[i] + times[i-1]) * (diffs[i] - mid))
            total_times += (times[i])
        
        if total_times > limit :
            left = mid + 1
        else :
            right = mid
    answer = right
    return answer