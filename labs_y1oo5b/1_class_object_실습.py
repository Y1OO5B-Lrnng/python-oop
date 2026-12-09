# 실습 1 나만의 학생 클래스
class Student:
    def __init__(self, name, score):
        self.name = name  # self.name 속성에. 받은 name 저장
        self.score = score  # self.score 속성에. 받은 score 저장

    def introduce(self):
        print(f"안녕하세요, 저는 {self.name}이고 점수는 {self.score}점입니다.")

    def is_pass(self):
        return self.score >= 60  # score가 60 이상이면 True, 아니면 False 리턴

s1 = Student("민수", 85)  # s1 변수에. Student 클래스로 "민수", 85점 객체 만듦
s2 = Student("지아", 45)  # s2 변수에. "지아", 45점 객체 만듦
s1.introduce()
s2.introduce()
print(s1.is_pass(), s2.is_pass())  # 두 학생의 합격 여부 출력

# 실습 2  통장 클래스
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner  # self.owner 속성에. 받은 owner 저장
        self.balance = balance  # self.balance 속성에. 받은 balance 저장, 안 넣으면 0

    def deposit(self, amount):
        self.balance += amount  # self.balance 속성에. amount 더함

    def withdraw(self, amount):
        if amount > self.balance:  # amount가 balance보다 크면
            print("잔액이 부족합니다")
            return  # 출금 안 하고 끝냄
        self.balance -= amount  # self.balance 속성에. amount 뺌

    def show(self):
        print(f"{self.owner}님의 잔액: {self.balance}원")

account = BankAccount("하늘", 10000)  # account 변수에. BankAccount 클래스로 "하늘", 10000원 통장 만듦
account.deposit(5000)  # 5000원 입금, 잔액 15000
account.withdraw(20000)  # 잔액보다 많아서 출금 안 됨
account.withdraw(3000)  # 3000원 출금, 잔액 12000
account.show()

# 실습 3 미니 챗봇 클래스
class ChatBot:
    def __init__(self, name):
        self.name = name  # self.name 속성에. 받은 name 저장
        self.history = []  # self.history 속성에. 빈 리스트로 대화 기록 시작

    def say(self, user_message):
        answer = f"[{self.name}] 기억할게요 → '{user_message}'"  # answer 변수에. 봇 답변 문자열 만듦
        print(answer)
        self.history.append((user_message, answer))  # self.history 리스트에. (사용자 메시지, 봇 답변) 끝에 추가

    def show_history(self):
        print(f"--- {self.name}의 대화 기록 ---")
        for i, (user_message, answer) in enumerate(self.history, start=1):  # enumerate 함수로 1번부터 번호 붙여 꺼냄
            print(f"{i}. 사용자: {user_message} / 봇: {answer}")

bot_a = ChatBot("코코")  # bot_a 변수에. ChatBot 클래스로 "코코" 봇 만듦
bot_b = ChatBot("모모")  # bot_b 변수에. "모모" 봇 만듦
bot_a.say("오늘 점심은 김밥")
bot_a.say("내일 비 온대")
bot_b.say("파이썬 공부 중")
bot_a.show_history()
bot_b.show_history()
