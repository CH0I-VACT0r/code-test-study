# --------------------
# 신호등 동기화 문제
# -------------------

# 어떤 도로에 차량 신호등이 n개 있습니다. 모든 신호등은 항상 초록불 → 노란불 → 빨간불 순서로 반복되며, 각 신호의 지속 시간은 신호등마다 다릅니다. 
# 시간은 1초부터 시작하며, 각 신호등은 처음에는 초록불 상태로 시작합니다.
# 이 도로에서는 가끔 정전이 일어나는데, 모든 신호등이 모두 노란불이 되면 정전이 발생한다는 사실이 밝혀졌습니다.

# 신호등 n개의 신호 주기를 담은 2차원 정수 배열 signals가 매개변수로 주어집니다. 
# 모든 신호등이 노란불이 되는 가장 빠른 시각(초)을 return 하도록 solution 함수를 완성해 주세요. 
# 만약 모든 신호등이 노란불이 되는 경우가 존재하지 않는다면 -1을 return 해주세요.

# 제한사항
# 2 ≤ signals의 길이 = n ≤ 5
# signals의 원소는 [G, Y, R] 형태의 길이가 3인 정수 배열입니다. 순서대로 초록불, 노란불, 빨간불의 지속 시간을 의미합니다.
# 1 ≤ G, Y, R ≤ 18
# 3 ≤ G + Y + R ≤ 20

import math

def solution(signals):
    answer = -1
    
    if not signals:
        return answer

    # 최소 공배수 구하기 
    cycles = [g + y + r for g,y,r in signals]
    lcm_time = cycles[0]
    for i in range(1, len(cycles)):
        lcm_time = (lcm_time * cycles[i]) // math.gcd(lcm_time, cycles[i])

    # 예시 입력 : [[2, 3, 2], [3, 1, 3], [2, 1, 1]]
    # cycles = [7,7,4]
    # lcm_time = 7
    # 첫 번째 반복문 이후 : lcm_time = (7 * 7) // 7 = 7
    # 두 번째 반복문 이후 : lcm time = (7 * 4) // 1 = 28

    # 0초부터 (lcm_time - 1)초까지 반복
    for t in range(lcm_time):
        all_yellow = True
        
        for g,y,r in signals:
            c = g + y + r

            # 노란불 구간 확인
            # t % c : 현재 시각 t에서 해당 신호등의 현재 주기 내 경과 시간
            # g초 이후부터 g + y초 이전까지
            if not (g <= t % c < g + y):
                all_yellow = False
                break

        # 모두 노랑이면 (t + 1)초 반환        
        if all_yellow:
            answer = t + 1
            break
            
    return answer