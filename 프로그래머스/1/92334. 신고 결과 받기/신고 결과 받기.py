def solution(id_list, report, k):
    report = set(report)
    cnt = dict()
    for r in report:
        _, reported = r.split()
        cnt[reported] = cnt.get(reported, 0) + 1
    
    banned = set()
    for reported in cnt.keys():
        if cnt[reported] >= k:
            banned.add(reported)
    
    cnt = dict()
    for i in id_list:
        cnt[i] = 0
        
    for r in report:
        user, reported = r.split()
        if reported in banned:
            cnt[user] += 1
    
    answer = []
    for c in cnt.values():
        answer.append(c)
        
    return answer