di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]

from collections import deque

def bfs(si, sj, land, v, column_arr) :
    n, m = len(land), len(land[0])
    
    cnt = 1
    
    col_no = set()
    q = deque()
    
    v[si][sj] = 1
    q.append((si, sj))
    col_no.add(sj)
    
    while q :
        ci, cj = q.popleft()
    
        for d in range(4) :
            ni, nj = ci + di[d], cj + dj[d]
            
            if 0<=ni<n and 0<=nj<m and v[ni][nj] == 0 and land[ni][nj] == 1 :
                v[ni][nj] = 1
                cnt += 1
                q.append((ni, nj))
                col_no.add(nj)
                
    return cnt, col_no
def solution(land):
    answer = 0
    n, m = len(land), len(land[0])
    
    v = [[0] * m for _ in range(n)]
    
    column_arr = [0] * m
    
    for i in range(n) :
        for j in range(m) :
            if land[i][j] == 1 and v[i][j] == 0 :
                cnt, col_no = bfs(i, j, land, v, column_arr)
                for c in col_no :
                    column_arr[c] += cnt
                
    for i in range(len(column_arr)) :
        answer = max(answer, column_arr[i])
        
    return answer