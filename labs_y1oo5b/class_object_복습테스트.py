# 문제 1: Product 클래스를 완성하세요
class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def info(self):
        print(f"[상품] {self.name} | 가격: {self.price}원 | 재고: {self.stock}개")

    def is_sold_out(self):
        return self.stock == 0

    def discount_price(self, rate):
        return int(self.price * (100 - rate) / 100)

p1 = Product("키보드", 30000, 5)
p2 = Product("마우스", 15000)
p1.info()
p2.info()
print(p1.is_sold_out(), p2.is_sold_out())
print(p1.discount_price(15))

# 🧪 자동 채점 (수정하지 마세요)
_a = Product("A", 10000, 3); _b = Product("B", 2000)
assert (_a.name, _a.price, _a.stock) == ("A", 10000, 3)
assert _b.stock == 0, "stock 기본값은 0"
assert _a.is_sold_out() is False and _b.is_sold_out() is True, "is_sold_out 은 print 가 아니라 return!"
assert _a.discount_price(15) == 8500 and isinstance(_a.discount_price(15), int)
assert _a.price == 10000, "discount_price 는 원래 price 를 바꾸면 안 돼요"
print("🎉 문제 1 통과!")

# 문제 2: PointCard 클래스를 완성하세요
class PointCard:
    def __init__(self, owner, point=0):
        self.owner = owner
        self.point = point

    def earn(self, pay):
        amount = pay * 5 // 100
        self.point += amount
        print(f"{amount}점 적립")

    def use(self, amount):
        if amount > self.point:
            print("포인트가 부족합니다")
            return
        self.point -= amount
        print(f"{amount}점 사용")

    def show(self):
        print(f"{self.owner}님의 포인트: {self.point}점")

card = PointCard("하늘")
card.earn(10000)
card.earn(3000)
card.use(1000)
card.use(600)
card.show()

# 🧪 자동 채점 (수정하지 마세요)
_c = PointCard("테스트")
assert _c.point == 0
_c.earn(10000); _c.earn(999)          # 500 + 49
assert _c.point == 549, f"5% 정수 적립 확인 (현재 {_c.point})"
_c.use(10000)
assert _c.point == 549, "부족하면 차감하지 않아야 해요"
_c.use(549)
assert _c.point == 0
_d = PointCard("다른사람", 100)
assert _d.point == 100 and _c.point == 0, "객체끼리 포인트가 섞이면 안 돼요"
print("🎉 문제 2 통과!")

# 문제 3: TodoList 클래스를 완성하세요
class TodoList:
    def __init__(self, owner):
        self.owner = owner
        self.tasks = []

    def add(self, task):
        self.tasks.append([task, False])
        print(f"[{self.owner}] 추가: {task}")

    def complete(self, number):
        if 1 <= number <= len(self.tasks):
            self.tasks[number - 1][1] = True
        else:
            print("없는 번호입니다")

    def show(self):
        print(f"--- {self.owner}의 할 일 ---")
        for i, (task, done) in enumerate(self.tasks, start=1):
            mark = "✔" if done else " "
            print(f"{i}. [{mark}] {task}")

    def count_left(self):
        return len([task for task in self.tasks if not task[1]])

a = TodoList("민수")
b = TodoList("지아")
a.add("장보기")
a.add("숙제")
b.add("운동")
a.complete(1)
b.complete(5)
a.show()
b.show()
print("남은 할 일:", a.count_left(), b.count_left())

# 🧪 자동 채점 (수정하지 마세요)
_x = TodoList("X"); _y = TodoList("Y")
_x.add("a"); _x.add("b"); _y.add("c")
assert len(_x.tasks) == 2 and len(_y.tasks) == 1, "목록이 섞였어요! tasks 를 어디서 만들었나요?"
_x.complete(2)
assert _x.tasks[1][1] is True and _x.tasks[0][1] is False, "번호는 1부터 시작"
_x.complete(0); _x.complete(3)        # 없는 번호 → 에러 없이 메시지만
assert _x.count_left() == 1 and _y.count_left() == 1
print("🎉 문제 3 통과!")

# 심화 1: ChatBot 클래스를 작성하세요
class ChatBot:
    bot_count = 0
    total_messages = 0

    def __init__(self, name, rules, max_history=3):
        self.name = name
        self.rules = rules
        self.max_history = max_history
        self.history = []
        ChatBot.bot_count += 1

    def say(self, msg):
        answer = "잘 모르겠어요."
        for keyword, reply in self.rules.items():
            if keyword in msg:
                answer = reply
                break
        print(f"[{self.name}] {answer}")
        self.history.append((msg, answer))
        if len(self.history) > self.max_history:
            self.history.pop(0)
        ChatBot.total_messages += 1
        return answer

    def summary(self):
        last = self.history[-1][0] if self.history else None
        return {"name": self.name, "count": len(self.history), "last": last}

ChatBot.bot_count = 0; ChatBot.total_messages = 0   # (재실행 대비 초기화)
coco = ChatBot("코코", {"안녕": "반가워요!", "날씨": "오늘은 맑아요."})
momo = ChatBot("모모", {"배고파": "냠냠, 밥 먹자!"}, max_history=5)

coco.say("안녕?")
coco.say("내일 날씨 어때?")
coco.say("파이썬 알아?")
coco.say("안녕 또 왔어")
momo.say("배고파")
print(coco.summary())
print(momo.summary())
print("봇 수:", ChatBot.bot_count, "/ 전체 메시지:", ChatBot.total_messages)

# 🧪 자동 채점 (수정하지 마세요)
ChatBot.bot_count = 0; ChatBot.total_messages = 0
_p = ChatBot("P", {"hi": "hello"}, max_history=2)
_q = ChatBot("Q", {})
assert ChatBot.bot_count == 2, "bot_count 는 클래스 변수로 증가해야 해요"
assert _p.history is not _q.history, "history 가 공유되고 있어요!"
assert _p.say("oh hi there") == "hello"
assert _q.say("hi") == "잘 모르겠어요.", "rules 도 봇마다 따로!"
_p.say("1"); _p.say("2")
assert [m for m, _ in _p.history] == ["1", "2"], "최근 max_history 개만 남겨야 해요"
assert ChatBot.total_messages == 4, f"모든 봇 메시지 합계 (현재 {ChatBot.total_messages})"
assert "total_messages" not in vars(_p), "self.total_messages += 1 함정에 빠졌어요!"
assert _q.summary() == {"name": "Q", "count": 1, "last": "hi"}
assert ChatBot("R", {}).summary()["last"] is None
print("🎉 심화 1 통과!")

# 심화 2: Account, Bank 클래스를 작성하세요
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.log = []

    def deposit(self, amount):
        if amount <= 0:
            print("금액이 올바르지 않습니다")
            return False
        self.balance += amount
        self.log.append(f"입금 +{amount}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("금액이 올바르지 않습니다")
            return False
        if amount > self.balance:
            print("잔액이 부족합니다")
            return False
        self.balance -= amount
        self.log.append(f"출금 -{amount}")
        return True

    def transfer(self, target, amount):
        if amount <= 0:
            print("금액이 올바르지 않습니다")
            return False
        if amount > self.balance:
            print("잔액이 부족합니다")
            return False
        self.balance -= amount
        target.balance += amount
        self.log.append(f"이체 -{amount} → {target.owner}")
        target.log.append(f"이체 +{amount} ← {self.owner}")
        return True

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}

    def open_account(self, owner, balance=0):
        if owner in self.accounts:
            print("이미 존재하는 계좌입니다")
            return None
        account = Account(owner, balance)
        self.accounts[owner] = account
        return account

    def find(self, owner):
        return self.accounts.get(owner)

    def transfer(self, from_owner, to_owner, amount):
        sender = self.find(from_owner)
        receiver = self.find(to_owner)
        if sender is None or receiver is None:
            print("계좌를 찾을 수 없습니다")
            return False
        return sender.transfer(receiver, amount)

    def total_balance(self):
        return sum(account.balance for account in self.accounts.values())

    def richest(self):
        return max(self.accounts, key=lambda owner: self.accounts[owner].balance)

bank = Bank("파이썬은행")
bank.open_account("영희", 10000)
bank.open_account("철수", 3500)
bank.open_account("영희")                 # 중복
bank.find("영희").deposit(5000)
bank.transfer("철수", "영희", 99999)       # 잔액 부족
bank.transfer("영희", "민지", 1000)        # 없는 계좌
bank.find("철수").withdraw(-100)          # 잘못된 금액
bank.transfer("영희", "철수", 2000)
bank.find("철수").withdraw(500)

for name in ["영희", "철수"]:
    acc = bank.find(name)
    print(f"{acc.owner}: {acc.balance}원 {acc.log}")
print(f"총액: {bank.total_balance()} / 최고 부자: {bank.richest()}")

# 🧪 자동 채점 (수정하지 마세요)
_bk = Bank("T")
_a = _bk.open_account("A", 1000); _b = _bk.open_account("B")
assert isinstance(_a, Account) and _bk.open_account("A") is None
assert _bk.find("A") is _a and _bk.find("Z") is None
assert _a.deposit(0) is False and _a.withdraw(-5) is False and _a.balance == 1000
assert _a.withdraw(5000) is False and _a.balance == 1000
assert _bk.transfer("A", "B", 5000) is False and (_a.balance, _b.balance) == (1000, 0), "실패 시 양쪽 다 그대로!"
assert _bk.transfer("A", "Z", 10) is False
assert _bk.transfer("A", "B", 400) is True and (_a.balance, _b.balance) == (600, 400)
assert _a.log == ["이체 -400 → B"] and _b.log == ["이체 +400 ← A"], f"log 형식 확인: {_a.log}, {_b.log}"
assert _bk.total_balance() == 1000
_b.deposit(1000)
assert _bk.richest() == "B" and _b.log[-1] == "입금 +1000"
print("🎉 심화 2 통과!")
