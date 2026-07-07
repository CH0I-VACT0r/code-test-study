# [PCCE 기출 문제] LV 0

# -----------------------
# 1번 / 문자 출력
# -----------------------
# 출력 예시
# 3
# 2
# 1

message = "Let's go!"

print("3\n2\n1")
print(message)

# -----------------------
# 2번 / 각도 합치기
# -----------------------
# 일반적으로 두 선분이 이루는 각도는 한 바퀴를 360도로 하여 표현합니다. 
# 따라서 각도에 360의 배수를 더하거나 빼더라도 같은 각을 의미합니다. 예를 들면, 30도와 390도는 같은 각도입니다.
# 주어진 코드는 각도를 나타내는 두 정수 angle1과 angle2가 주어질 때, 이 두 각의 합을 0도 이상 360도 미만으로 출력하는 코드입니다. 
# 코드가 올바르게 작동하도록 한 줄을 수정해 주세요.

angle1 = int(input())
angle2 = int(input())

sum_angle = (angle1 + angle2) % 360 # 수정
print(sum_angle)

# -----------------------
# 3번 / 수 나누기
# -----------------------
# 2자리 이상의 정수 number가 주어집니다. 
# 주어진 코드는 이 수를 2자리씩 자른 뒤, 자른 수를 모두 더해서 그 합을 출력하는 코드입니다. 
# 코드가 올바르게 작동하도록 한 줄을 수정해 주세요.

number = int(input())

answer = 0

for i in range((number//100)+1): # 수정
    answer += number % 100
    number //= 100

print(answer)

# -----------------------
# 4번 / 병과 분류
# -----------------------
# 퓨쳐종합병원에서는 접수한 환자가 진료받을 병과에 따라 자동으로 환자 코드를 부여해 주는 프로그램이 있습니다. 
# 환자 코드의 마지막 네 글자를 보면 환자가 어디 병과에서 진료를 받아야 할지 알 수 있습니다. 
# 예를 들어 환자의 코드가 "_eye"로 끝난다면 안과를, "head"로 끝난다면 신경외과 진료를 보게 됩니다. 
# 환자 코드의 마지막 글자에 따른 병과 분류 기준은 다음과 같습니다.
# 마지막 글자	병과
# "_eye"	"Ophthalmologyc"
# "head"	"Neurosurgery"
# "infl"	"Orthopedics"
# "skin"	"Dermatology"
# 환자의 코드를 나타내는 문자열 code를 입력받아 위 표에 맞는 병과를 출력하도록 빈칸을 채워 코드를 완성해 주세요. 
# 위 표의 단어로 끝나지 않는다면 "direct recommendation"를 출력합니다.

code = input()
last_four_words = code[-4:]

if last_four_words == "_eye" :
    print("Ophthalmologyc")
elif last_four_words == "head" :
    print("Neurosurgery")
elif last_four_words == "infl" :
    print("Orthopedics")
elif last_four_words == "skin" :
    print("Dermatology")
else:
    print("direct recommendation")

# -----------------------
# 5번 / 심폐소생술
# -----------------------
# 심폐소생술은 다음과 같은 순서를 통해 실시합니다.
# 1. 심정지 및 무호흡 확인 [check]
# 2. 도움 및 119 신고 요청 [call]
# 3. 가슴압박 30회 시행 [pressure]
# 4. 인공호흡 2회 시행 [respiration]
# 5. 가슴압박, 인공호흡 반복 [repeat]
# 주어진 solution 함수는 심폐소생술을 하는 방법의 순서가 담긴 문자열들이 무작위 순서로 담긴 리스트 cpr이 주어질 때 
# 각각의 방법이 몇 번째 단계인지 순서대로 담아 return하는 함수입니다. 
# solution 함수가 올바르게 작동하도록 빈칸을 채워 solution 함수를 완성해 주세요.

def solution5(cpr):
    answer = []
    basic_order = ["check", "call", "pressure", "respiration", "repeat"]
    for action in cpr:
        for i in range(len(basic_order)):
            if action == basic_order[i]:
                answer.append(i + 1)
    return answer

# -----------------------
# 6번 / 물 부족
# -----------------------
# 현재 저수지에 저장된 물의 양을 나타내는 정수 storage와 지난 달 물 사용량을 나타내는 정수 usage, 
# 월별 물 사용량이 전 달 대비 어떻게 변하는지 저장된 정수 리스트 change가 주어질 때 몇 달 뒤 물이 부족해지는지 return 하도록 
# solution 함수를 작성하려 합니다. 코드가 올바르게 작동하도록 한 줄을 수정해 solution 함수를 완성해 주세요. 
# 가뭄이 끝날때 까지 저수지의 물이 남아 있다면 -1을 return합니다.

def solution6(storage, usage, change):
    total_usage = 0
    for i in range(len(change)):
        usage += usage * change[i]/100 # 수정
        total_usage += usage
        if total_usage > storage:
            return i
    
    return -1

# -----------------------
# 7번 / 버스
# -----------------------
# 주어진 solution함수는 버스의 좌석 개수 seat, 기점에서 출발한 버스가 순서대로 방문한 정거장에서 
# 승객이 승/하차한 정보를 담은 2차원 문자열 리스트 passengers가 주어질 때, 버스에 남아있는 좌석의 개수를 return 하는 함수입니다. 
# solution 함수가 올바르게 작동하도록 빈칸을 채워 solution함수를 완성해 주세요.

def func1(num):
    if 0 > num:
        return 0
    else:
        return num

def func2(num):
    if num > 0:
        return 0
    else:
        return num

def func3(station):
    num = 0
    for people in station:
        if people == "Off":
            num += 1
    return num

def func4(station):
    num = 0
    for people in station:
        if people == "On":
            num += 1
    return num


def solution7(seat, passengers):
    num_passenger = 0
    for station in passengers:
        num_passenger += func4(station)
        num_passenger -= func3(station)

    answer = func1 (seat -  num_passenger)
    return answer

# -----------------------
# 8번 / 닉네임 규칚
# -----------------------
# 주어진 solution 함수는 사용할 수 없는 닉네임 nickname을 받아 사용할 수 있는 닉네임으로 바꿔주는 함수입니다. 
# 이때 닉네임을 변경하는 규칙은 다음과 같으며 첫 번째 규칙부터 순서대로 적용합니다.

# 1. 소문자 l을 대문자 I로 변경합니다.
# 2. 소문자 w를 두 개의 소문자 v, 즉 vv로 변경합니다.
# 3. 대문자 W를 두 개의 대문자 V, 즉 VV로 변경합니다.
# 4. 대문자 O를 숫자 0으로 변경합니다.
# 5. 수정된 닉네임의 길이가 4 미만일 경우 뒤에 소문자 o를 길이가 4가 될때까지 이어붙입니다.
# 6. 수정된 닉네임의 길이가 8보다 클 경우 8번째 문자까지만 사용합니다.
# 주어진 solution 함수에는 위의 규칙 중 올바르게 적용되지 않는 것이 있습니다. solution 함수가 올바르게 작동하도록 한 줄을 수정해주세요.

def solution8(nickname):
    answer = ""
    for letter in nickname:
        if letter == "l":
            answer += "I"
        elif letter == "w":
            answer += "vv"
        elif letter == "W":
            answer += "VV"
        elif letter == "O":
            answer += "0"
        else:
            answer += letter
    while len(answer) < 4:
        answer += "o"
    if len(answer) > 8:
        answer = answer[:8]
    return answer