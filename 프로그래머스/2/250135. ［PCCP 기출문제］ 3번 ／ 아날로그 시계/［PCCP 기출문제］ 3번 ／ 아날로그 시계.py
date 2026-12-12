"""
초침이 시침/분침과 겹칠 때 마다 알람이 울림.
전부 다 겹칠때는 1회만 인정함.

00시 00분 00초, 12시 00분 00초 일 때, 시침/분침/초침 모두 겹침.
저때를 제외하고는 정수로서 겹치는 시간은 없음 다 초과해야함.
그러면 나머지는 다 지나가는 걸로 처리를 하고
예외처리로 저 00시와 12시를 지정하자.
"""
class Time :
    def __init__(self, time) :
        self.time = time
        
    def toSecond(self) :
        return self.time
        
    def getDegree(self) :
        h = self.time // 3600
        m = (self.time%3600) // 60
        s = (self.time%3600) % 60
        deg_h = (h%12) * 30 + m*0.5 + s * (1/120)
        deg_m = m * 6 + s*0.1
        deg_s = s*6
        return [deg_h, deg_m, deg_s]
        
def hourMatch(cnt, nxt) :
    if cnt[0] > cnt[2] and nxt[0] <= nxt[2] :
        return True
    
    if cnt[2] == 354 and cnt[0] > 354 :
        return True
    
    return False

def minuteMatch(cnt, nxt) :
    if cnt[1] > cnt[2] and nxt[1] <= nxt[2] :
        return True
    
    if cnt[2] == 354 and cnt[1] > 354 :
        return True
    
    return False

def solution(h1, m1, s1, h2, m2, s2):
    answer = 0
    
    start = Time(h1 * 3600 + m1 * 60 + s1).toSecond()
    end = Time(h2 * 3600 + m2 * 60 + s2).toSecond()
    
    for i in range(start, end) :
        cnt = Time(i).getDegree()
        nxt = Time(i+1).getDegree()
        
        hMatch = hourMatch(cnt, nxt)
        mMatch = minuteMatch(cnt, nxt)
        
        if hMatch and mMatch :
            if nxt[0] == nxt[1] :
                answer += 1
            else :
                answer += 2
                
        elif hMatch or mMatch :
            answer += 1
            
    if start == 0 or start == 43200 :
        answer += 1
        
    return answer