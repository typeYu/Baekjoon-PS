def solution(n, w, num):
    col = (w - 1) - (num - 1) % w if (num - 1) // w % 2 == 1 else (num - 1) % w  # 꺼낼 상자 있는 열 번호
    stairs = (n - 1) // w - (num - 1) // w # 맨 위층 빼고 꺼낼 상자까지 쌓여있는 층
    
    if (n - 1) // w % 2 == 0:
        top = 1 if col <= (n - 1) % w else 0
    else:
        top = 1 if col >= (w - 1) - (n - 1) % w else 0
    
    return stairs + top