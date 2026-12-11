from collections import deque

def solution(A, B):
    A, B = deque(A), deque(B)
    
    answer = 0
    while True:
        if A == B:
            return answer
        
        if answer >= len(A):
            return -1
        
        i = A.pop()
        A.appendleft(i)
        answer += 1
    
    