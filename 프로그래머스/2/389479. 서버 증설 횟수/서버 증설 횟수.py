def solution(players, m, k):
    server = [0] * len(players)
    ans = 0
    for i in range(len(players)):
        need = players[i] // m # 필요한 서버 수
        if need > server[i]:
            add = need - server[i] # 이만큼 서버 늘려야
            ans += add
            for j in range(k):
                if i + j >= len(players):
                    break
                server[i + j] += add
    
    return ans
            
            