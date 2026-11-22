from collections import defaultdict

def solution(points, routes):
    answer = 0
    dt = defaultdict(int)
    
    for i in range(len(points)) :
        for j in range(len(points[0])) :
            points[i][j] -= 1
    
    points = [[-1, -1]] + points
    
    for route in routes :
        depth = 0
        
        for i in range(1, len(route)) :
            r, c, dst_r, dst_c = points[route[i-1]][0], points[route[i-1]][1], points[route[i]][0], points[route[i]][1]
            if i == 1 :
                dt[(depth, r, c)] += 1
                depth += 1
                
            while r != dst_r or c != dst_c :
                if r > dst_r :
                    r -= 1
                elif r < dst_r :
                    r += 1
                elif c > dst_c :
                    c -= 1
                elif c < dst_c :
                    c += 1
                    
                dt[(depth, r, c)] += 1
                depth += 1
                
    for key in dt :
        if dt[key] > 1 :
            answer += 1
                
    return answer