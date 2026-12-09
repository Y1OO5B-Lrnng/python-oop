# 실습 1 안전한 학생 클래스
class Student:
    def __init__(self, name, score=0):
        self.name = name  # self.name 속성에. 받은 name 저장, public
        self.__score = 0  # self.__score 속성에. 0으로 먼저 만듦, private
        self.set_score(score)  # 처음 점수도 set_score로 검사해서 넣음

    def get_score(self):
        return self.__score

    def set_score(self, value):
        if 0 <= value <= 100:  # value가 0~100 사이일 때만
            self.__score = value  # self.__score 속성에. value 넣음
        else:
            print("점수는 0~100 사이여야 합니다")

    def is_pass(self):
        return self.__score >= 60  # 60 이상이면 True, 아니면 False 리턴

s = Student("민수", 85)  # s 변수에. Student 클래스로 "민수", 85 객체 만듦
print(s.name, s.get_score(), s.is_pass())
s.set_score(150)  # 범위 밖이라 안내만 나오고 점수 그대로
print(s.get_score())
s.set_score(40)  # s 객체 점수를 40으로 바꿈
print(s.get_score(), s.is_pass())

# 실습 2  API 키를 숨기는 클라이언트
class ApiClient:
    def __init__(self, service_name, api_key):
        self.service_name = service_name  # self.service_name 속성에. 받은 service_name 저장, public
        self.__api_key = api_key  # self.__api_key 속성에. 받은 api_key 저장, private
        self._call_count = 0  # self._call_count 속성에. 0부터 시작, protected

    def get_masked_key(self):
        return self.__api_key[:4] + "*" * (len(self.__api_key) - 4)  # 앞 4글자 + 남은 글자 수만큼 * 붙여 리턴

    def ask(self, prompt):
        self._call_count += 1  # self._call_count 속성에. 1 더함
        return f"[{self.service_name}] 답변: '{prompt}'"

    def get_call_count(self):
        return self._call_count

client = ApiClient("FakeGPT", "sk-test-1234")
print("서비스:", client.service_name)
print("키(가림):", client.get_masked_key())     # 기대값: sk-t********
print(client.ask("안녕?"))
print(client.ask("파이썬이 뭐야?"))
print("호출 횟수:", client.get_call_count())     # 기대값: 2

try:
    print(client.__api_key)
except AttributeError as e:
    print("❌ 키 접근 차단:", e)

# 실습 3 [중급 · 포트폴리오용 · 25분] 챗봇 v3 — 기록을 보호하기
class ChatBot:
    def __init__(self, name, max_history=3):
        self.name = name  # self.name 속성에. 받은 name 저장, public
        self.__history = []  # self.__history 속성에. 빈 리스트로 시작, private
        self._max_history = max_history  # self._max_history 속성에. 받은 max_history 저장, 안 넣으면 3

    def say(self, message):
        self.__history.append(message)  # self.__history 리스트에. message 끝에 추가
        if len(self.__history) > self._max_history:  # 기록 개수가 _max_history보다 많으면
            self.__history.pop(0)  # 맨 앞(가장 오래된 것) 삭제
        print(f"[{self.name}] 기억할게요 → '{message}'")

    def get_history(self):
        return self.__history[:]  # 처음부터 끝까지 잘라서 새 리스트로 리턴

    def count(self):
        return len(self.__history)  # len 함수로 기록 개수 셈

bot = ChatBot("코코")
bot.say("안녕")
bot.say("날씨 알려줘")
bot.say("노래 추천해줘")
bot.say("파이썬 재밌다")

print("기록:", bot.get_history())
print("개수:", bot.count())              # 기대값: 3

copied = bot.get_history()
copied.clear()
print("조작 시도 후 원본:", bot.get_history())   # 기대값: 기록 3개 그대로
