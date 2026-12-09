# 문제 1. 부모 클래스 Payment
class Payment:
    def __init__(self, amount):
        self.amount = amount
    def fee(self):
        raise NotImplementedError(f"{type(self).__name__}은 fee() 기능을 구현해야함") # 오버라이딩
    def approve_message(self): #각각 결제수단에서 구동되는 로직이 다르므로 재정의 필요
        raise NotImplementedError(f"{type(self).__name__}은 approve_message() 기능을 구현해얃됨")
    def settle_amount(self):
        return self.amount - self.fee() # amount(결제금액) - fee(수수료)

# 문제 2. 자식 클래스 3개
class CardPayment(Payment):
    def fee(self):
        return self.amount * 25 // 1000
    def approve_message(self):
        return "[카드] 카드사 승인 완료"

class EasyPayment(Payment):
    def fee(self):
        return self.amount * 18 // 1000
    def approve_message(self):
        return "[간편결제] 앱 푸시 승인 완료"

class BankTransfer(Payment):
    def fee(self):
        return 500
    def approve_message(self):
        return "[계좌이체] 입금 확인 대기"

# 문제 3. 리스트 하나, for 문 하나로 정산 (if, isinstance 없이)
payments = [
    CardPayment(100_000),
    EasyPayment(50_000),
    BankTransfer(200_000)
]

total_fee = 0
total_settle = 0

for p in payments:
    total_fee += p.fee()
    total_settle += p.settle_amount()
    print(f"{p.approve_message():22} 결제 {p.amount:>8,}원 수수료 {p.fee():>5,}원")
print(f"총 수수료: {total_fee:,}원 / 총 정산 금액: {total_settle:,}원")

# 확인 셀 (문제 1~3)
assert CardPayment(100_000).fee() == 2_500
assert EasyPayment(50_000).fee() == 900
assert BankTransfer(200_000).fee() == 500
assert CardPayment(100_000).settle_amount() == 97_500
assert total_fee == 3_900
assert total_settle == 346_100
print("문제 1~3 통과!")

# 문제 4. 포인트 결제 추가. settle()은 주어진 코드 그대로
def settle(payments):
    """일일 정산 — 결제 수단을 묻지 않는다"""
    total_fee = sum(p.fee() for p in payments)
    total_settle = sum(p.settle_amount() for p in payments)
    print(f"{p.approve_message():22} 결제 {p.amount:>8,}원 수수료 {p.fee():>5,}원")
    print(f"총 수수료: {total_fee:,}원 / 총 정산 금액: {total_settle:,}원")
    return total_fee, total_settle

class PointPayment(Payment):
    def fee(self):
        return 0
    def approve_message(self):
        return "[포인트] 즉시 차감 완료"

payments.append(PointPayment(30_000))
result = settle(payments)

# 확인 셀 (문제 4)
assert PointPayment(30_000).fee() == 0
assert PointPayment(30_000).settle_amount() == 30_000
assert result == (3_900, 376_100)
print("문제 4 통과! 수정한 곳: 클래스 1개 추가 + 리스트 1줄 추가")

# 도전. fee()를 빼먹은 자식 클래스는 언제 오류가 날까
class GiftCardPayment(Payment):
    def approve_message(self):
        return "[상품권] 잔액 차감 완료"

g = GiftCardPayment(10_000)          # 1) 객체 생성은?
try:
    g.settle_amount()                # 2) 정산 시점은?
except NotImplementedError as e:
    print("NotImplementedError:", e)

# 도전. abc.ABC + @abstractmethod 버전
from abc import ABC, abstractmethod

class PaymentABC(ABC):
    def __init__(self, amount):self.amount = amount

    @abstractmethod # compiler한테 어노테이션하는 거임. 지금 signture만 정의했다고 말하는 약속. 용도는 디자인
    def fee(self): ... # 구현 여기서는 안 하는데 자식 클래스 어디에선가 구현하겠다는 뜻

    @abstractmethod
    def approve_message(self): ... # 얘는 Body가 없다는 의미

    def settle_amount(self):
        return self.amount - self.fee() # 구현부가 Body

class GiftCardPaymentABC(PaymentABC):
    def fee(self):
        return 0
    def approve_message(self):
        return "[상품권] 잔액 차감 완료"

try:
    GiftCardPaymentABC(10_000)
    print("객체가 만들어졌습니다 — 추상 메서드를 확인하세요")
except TypeError as e:
    print("TypeError:", e)
