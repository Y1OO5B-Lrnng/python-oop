# 실습 1 교통수단 클래스
class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def info(self):
        print(f"{self.name}: 바퀴 {self.wheels}개")

class Car(Vehicle):
    def __init__(self, name):
        super().__init__(name, 4)
    def honk(self):
        print("빵빵!")

class Bicycle(Vehicle):
    def __init__(self, name):
        super().__init__(name, 2)
    def ring(self):
        print("따르릉!")

car = Car("소나타")
bike = Bicycle("자전거")

car.info();  car.honk()      # 기대: 소나타: 바퀴 4개 / 빵빵!
bike.info(); bike.ring()     # 기대: 자전거: 바퀴 2개 / 따르릉!

# 실습 2 중복 제거! ApiClient 상속 구조
class ApiClient:
    def __init__(self, service_name, api_key):
        self.service_name = service_name  # self.service_name 속성에. 받은 service_name 저장, public
        self.__api_key = api_key  # self.__api_key 속성에. 받은 api_key 저장, private
        self._call_count = 0  # self._call_count 속성에. 0부터 시작, protected

    def get_masked_key(self):
        return self.__api_key[:4] + "*" * (len(self.__api_key) - 4)  # 앞 4글자 + 남은 글자 수만큼 * 붙여 리턴

    def ask(self, prompt):
        self._call_count += 1  # self._call_count 속성에. 1 더함
        return f"[{self.service_name}] 기본 응답: {prompt}"

    def get_call_count(self):
        return self._call_count

class OpenAIClient(ApiClient):
    def __init__(self, api_key, model="gpt-4"):
        super().__init__("OpenAI", api_key)  # 부모 생성자 호출, 서비스명은 "OpenAI"로 고정
        self.model = model  # self.model 속성에. 받은 model 저장, 안 넣으면 "gpt-4"

    def ask(self, prompt):
        super().ask(prompt)  # 부모 ask로 호출 횟수만 늘림, 리턴값은 안 씀
        return f"[OpenAI/{self.model}] {prompt}"

class GeminiClient(ApiClient):
    def __init__(self, api_key):
        super().__init__("Gemini", api_key)  # 부모 생성자 호출, 서비스명은 "Gemini"로 고정

    def ask(self, prompt):
        self._call_count += 1  # 부모가 만든 protected 속성이라 자식에서 바로 씀
        return f"[Gemini] {prompt} (안전필터 통과)"

gpt = OpenAIClient("sk-aaaa1111", model="gpt-4o")
gem = GeminiClient("gm-bbbb2222")

print(gpt.ask("파이썬이 뭐야?"))
print(gpt.ask("한 줄 요약해줘"))
print(gem.ask("파이썬이 뭐야?"))

print("키 마스킹:", gpt.get_masked_key())       # 기대: sk-a 뒤가 모두 * 로 가려진 형태
print("GPT 호출수:", gpt.get_call_count())      # 기대: 2
print("Gemini 호출수:", gem.get_call_count())   # 기대: 1
print("둘 다 ApiClient 인가?", isinstance(gpt, ApiClient), isinstance(gem, ApiClient))

# 실습 3 [중급 · 포트폴리오용 · 25분] 특화 챗봇 만들기
class ChatBot:
    def __init__(self, name):
        self.name = name  # self.name 속성에. 받은 name 저장, public
        self.__history = []  # self.__history 속성에. 빈 리스트로 시작, private

    def _reply(self, message):
        return f"'{message}' 라고 하셨네요"

    def say(self, message):
        self.__history.append(message)  # self.__history 리스트에. message 끝에 추가
        print(f"[{self.name}] {self._reply(message)}")  # self가 자식 객체면 자식의 _reply가 불림

    def count(self):
        return len(self.__history)  # len 함수로 기록 개수 셈

class TranslateBot(ChatBot):
    def _reply(self, message):
        return f"[번역] {message} → (영어 번역 결과)"

class SummaryBot(ChatBot):
    def _reply(self, message):
        return f"[요약] {message[:5]}..."  # message 앞 5글자만 잘라 씀

basic = ChatBot("기본봇")
trans = TranslateBot("번역봇")
summ  = SummaryBot("요약봇")

sentence = "파이썬 객체지향은 재미있습니다"
basic.say(sentence)
trans.say(sentence)
summ.say(sentence)

trans.say("한 번 더 번역해줘")
print("번역봇 기록:", trans.count(), "개")   # 기대: 2
print("요약봇 기록:", summ.count(), "개")    # 기대: 1

# 문제2. 상속 구조 만들기
class GameObject:
    def __init__(self, name, x=0, y=0):
        self.name = name
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def info(self):
        return f"{self.name} ({self.x}, {self.y})"

class Character(GameObject):
    pass

class Monster(GameObject):
    def __init__(self, name, power, x=0, y=0):
        super().__init__(name, x, y)
        self.power = power

class Warrior(Character):
    pass

class Wizard(Character):
    pass

class Dragon(Monster):
    pass

class Slime(Monster):
    pass

d = Dragon("드래곤", 50)
d.move(3, 4)
print(d.info())
print(isinstance(d, Monster), isinstance(d, GameObject), isinstance(d, Character))

# 문제3. 구성으로 캐릭터 완성하기
class HP:
    def __init__(self, max_hp):
        self.max_hp = max_hp
        self.current = max_hp

    def damage(self, amount):
        self.current = max(self.current - amount, 0)

    def is_alive(self):
        return self.current > 0

class Weapon:
    def __init__(self, name, power):
        self.name = name
        self.power = power

class Skill:
    def __init__(self, name, multiplier):
        self.name = name
        self.multiplier = multiplier

class Armor:
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense

class Character(GameObject):
    def __init__(self, name, max_hp, weapon, skill, armor):
        super().__init__(name)
        self.hp = HP(max_hp)
        self.weapon = weapon
        self.skill = skill
        self.armor = armor

    def attack(self):
        return self.weapon.power

    def use_skill(self):
        return int(self.weapon.power * self.skill.multiplier)

    def take_damage(self, amount):
        real = max(amount - self.armor.defense, 0)
        self.hp.damage(real)
        return real

    def change_weapon(self, weapon):
        self.weapon = weapon

class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, 150, Weapon("롱소드", 20), Skill("강타", 1.5), Armor("판금갑옷", 10))

class Wizard(Character):
    def __init__(self, name):
        super().__init__(name, 90, Weapon("지팡이", 8), Skill("파이어볼", 4.0), Armor("로브", 2))

w = Warrior("아서")
z = Wizard("멀린")

print(w.attack(), w.use_skill(), z.use_skill())
print(w.take_damage(25), w.hp.current)
print(z.take_damage(25), z.hp.current)

w.change_weapon(Weapon("전투도끼", 30))
print(w.attack(), w.use_skill())
