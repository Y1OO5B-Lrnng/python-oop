# 실습 1 [초급~중급] 도형 면적 계산기
import math
from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        pass

class EquilateralTriangle(Shape):
    def __init__(self, side):
        super().__init__("정삼각형")
        self.side = side

    def area(self):
        return (math.sqrt(3) / 4) * self.side ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("직사각형")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("원")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

shapes = [EquilateralTriangle(10), Rectangle(10, 5), Circle(3)]

for s in shapes:
    print(f"{s.name}: {s.area():.2f}")

total = sum(s.area() for s in shapes)
print(f"전체 면적 합계: {total:.2f}")

# 실습 2 [중급] if 지옥 탈출! AI 라우터 리팩터링
from abc import ABC, abstractmethod

class BaseClient(ABC):
    def __init__(self, service_name, api_key):
        self.service_name = service_name  # self.service_name 속성에. 받은 service_name 저장
        self.__api_key = api_key  # self.__api_key 속성에. 받은 api_key 저장, private
        self._call_count = 0  # self._call_count 속성에. 0부터 시작, protected

    @abstractmethod
    def ask(self, prompt):
        pass   # 추상 메서드 (내용 없음)

    def get_masked_key(self):
        return self.__api_key[:4] + "*" * (len(self.__api_key) - 4)  # 앞 4글자 + 남은 글자 수만큼 * 붙여 리턴

    def get_call_count(self):
        return self._call_count

class OpenAIClient(BaseClient):
    def __init__(self, api_key, model="gpt-4o"):
        super().__init__("OpenAI", api_key)  # 부모 생성자 호출, 서비스명은 "OpenAI"로 고정
        self.model = model  # self.model 속성에. 받은 model 저장, 안 넣으면 "gpt-4o"

    def ask(self, prompt):
        self._call_count += 1  # self._call_count 속성에. 1 더함
        return f"[OpenAI/{self.model}] {prompt}"

class GeminiClient(BaseClient):
    def __init__(self, api_key):
        super().__init__("Gemini", api_key)  # 부모 생성자 호출, 서비스명은 "Gemini"로 고정

    def ask(self, prompt):
        self._call_count += 1
        return f"[Gemini] {prompt} (안전필터 통과)"

class ClaudeClient(BaseClient):
    def __init__(self, api_key):
        super().__init__("Claude", api_key)  # 부모 생성자 호출, 서비스명은 "Claude"로 고정

    def ask(self, prompt):
        self._call_count += 1
        return f"[Claude] {prompt} (근거와 함께 답변)"

def ask_all(clients, prompt):
    for client in clients:  # clients 리스트에서 하나씩 client에
        print(client.ask(prompt))  # 객체마다 자기 ask가 불림, if 필요 없음

clients = [
    OpenAIClient("sk-aaaa1111"),
    GeminiClient("gm-bbbb2222"),
    ClaudeClient("cl-cccc3333"),
]
ask_all(clients, "파이썬이 뭐야?")

print()

# 실습 2 도전: LlamaClient를 추가해도 ask_all을 고치지 않아도 되는지 확인
class LlamaClient(BaseClient):  # LlamaClient 클래스. BaseClient를 부모로 물려받음
    def __init__(self, api_key):
        super().__init__("Llama", api_key)  # 부모 생성자 호출, 서비스명은 "Llama"로 고정

    def ask(self, prompt):
        self._call_count += 1
        return f"[Llama] {prompt}"

ask_all(clients + [LlamaClient("ll-dddd4444")], "파이썬이 뭐야?")  # 기존 clients 리스트에 Llama 객체 더해서 그대로 넘김

# 실습 3 [중급] 통합 챗봇 매니저
from abc import ABC, abstractmethod

class BaseBot(ABC):
    def __init__(self, name):
        self.name = name  # self.name 속성에. 받은 name 저장
        self._log = []  # self._log 속성에. 빈 리스트로 시작, protected

    @abstractmethod
    def handle(self, message):
        pass

    def run(self, message):
        self._log.append(message)  # self._log 리스트에. message 끝에 추가
        print(f"[{self.name}] {self.handle(message)}")  # 객체마다 자기 handle 결과 출력

    def log_count(self):
        return len(self._log)  # len 함수로 기록 개수 셈

class EchoBot(BaseBot):
    def handle(self, message):
        return f"그대로: {message}"

class UpperBot(BaseBot):
    def handle(self, message):
        return f"대문자: {message.upper()}"  # message를 대문자로 바꿔 씀

class LengthBot(BaseBot):
    def handle(self, message):
        return f"글자수: {len(message)}자"  # len 함수로 message 글자 수 셈

class BotManager:
    def __init__(self):
        self.bots = []  # self.bots 속성에. 봇 객체 담을 빈 리스트

    def add(self, bot):
        self.bots.append(bot)  # self.bots 리스트에. bot 객체 끝에 추가
        print(f"{bot.name} 등록 완료")

    def broadcast(self, message):
        for bot in self.bots:  # self.bots 리스트에서 하나씩 bot에
            bot.run(message)

    def report(self):
        for bot in self.bots:
            print(f"{bot.name}: {bot.log_count()}건")

manager = BotManager()
manager.add(EchoBot("에코봇"))
manager.add(UpperBot("대문자봇"))
manager.add(LengthBot("글자수봇"))

manager.broadcast("hello python")
manager.broadcast("AI service")
manager.report()
