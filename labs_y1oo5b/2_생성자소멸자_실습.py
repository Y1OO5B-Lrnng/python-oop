# 실습 1: 정삼각형 클래스 Figure
import math

class Figure:
    def __init__(self, length, name):
        self.length = length  # self.length 속성에. 받은 length 저장
        self.name = name  # self.name 속성에. 받은 name 저장

    def get_area(self):
        return (math.sqrt(3) / 4) * self.length ** 2

    def get_name(self):
        return self.name  # self.name 속성 리턴

    def __del__(self):
        print("object is deleted")

fig = Figure(10, "정삼각형")  # fig 변수에. Figure 클래스로 한 변 10, 이름 "정삼각형" 객체 만듦
print(fig.get_name())
print(f"{fig.get_area():.2f}")  # get_area 결과를 소수 둘째 자리까지 출력
del fig  # fig 변수 삭제

# 실습 2: AI API 클라이언트 흉내 내기
class ApiClient:
    def __init__(self, service_name):
        self.service_name = service_name  # self.service_name 속성에. 받은 service_name 저장
        self.call_count = 0  # self.call_count 속성에. 0부터 시작
        print(f"[{self.service_name}] 연결 시작")

    def ask(self, prompt):
        self.call_count += 1  # self.call_count 속성에. 1 더함
        return f"[{self.service_name}] 답변: '{prompt}' 에 대한 가짜 응답"

    def __del__(self):
        print(f"[{self.service_name}] 연결 종료 (총 {self.call_count}회 호출)")

client = ApiClient("FakeGPT")
print(client.ask("안녕?"))
print(client.ask("파이썬이 뭐야?"))
del client

# 실습 3: 챗봇 v2 만들기
class ChatBot:
    def __init__(self, name, greeting="안녕하세요!"):
        self.name = name  # self.name 속성에. 받은 name 저장
        self.greeting = greeting  # self.greeting 속성에. 받은 greeting 저장, 안 넣으면 "안녕하세요!"
        self.history = []  # self.history 속성에. 빈 리스트로 대화 기록 시작
        print(f"[{self.name}] {self.greeting}")

    def say(self, user_message):
        print(f"[{self.name}] 기억할게요 → '{user_message}'")
        self.history.append(user_message)  # self.history 리스트에. user_message 끝에 추가

    def __del__(self):
        print(f"[{self.name}] 안녕히 계세요. 오늘 대화는 {len(self.history)}개였어요.")  # len 함수로 history 개수 셈

bot_a = ChatBot("코코")  # bot_a 변수에. 인사말은 기본값
bot_b = ChatBot("모모", greeting="반가워요!")  # bot_b 변수에. 인사말 직접 지정
bot_a.say("오늘 점심은 김밥")
bot_a.say("내일 비 온대")
bot_b.say("파이썬 공부 중")
del bot_a
del bot_b
