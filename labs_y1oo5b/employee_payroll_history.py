# 급여 계산만 담당
class Salary:
    def __init__(self, base_pay, bonus, overtime):
        self.base_pay = base_pay
        self.bonus = bonus
        self.overtime = overtime

    def get_total(self):
        pay = self.base_pay + self.bonus + self.overtime
        return pay

    def get_tax(self):
        tax = self.get_total() * 0.1
        return tax

    def get_net(self):
        net = self.get_total() - self.get_tax()
        return net

class WorkHistory:
    def __init__(self, company, position, start_year, end_year):
        self.company = company        # 회사명
        self.position = position      # 직급
        self.start_year = start_year  # 입사연도
        self.end_year = end_year      # 퇴사연도

    def get_years(self):
        return self.end_year - self.start_year

    def to_string(self):
        return (f"{self.company}\t{self.position}\t{self.start_year}\t"
                f"{self.end_year}\t{self.get_years()}")

# 사원정보 + Salary 객체를 속성으로 가진다. (has-a)
class Employee:
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary    # 1:1 Salary
        self.histories = []     # WorkHistory 객체를 담을 리스트 (1:n)

    def add_history(self, history):
        self.histories.append(history)

    def to_string(self):
        return (f"{self.name}\t{self.dept}\t{self.get_career()}\t"
                f"{self.salary.get_total()}\t"
                f"{self.salary.get_tax()}\t"
                f"{self.salary.get_net()}")

    def get_career(self):
        total = 0
        for h in self.histories:
            total += h.get_years()
        return total

# 사원 생성
kimminsu = Employee("김민수", "기획팀", Salary(300, 50, 20))
parkhaneul = Employee("박하늘", "마케팅팀", Salary(320, 40, 30))  # 신입
leejia = Employee("이지아", "기획팀", Salary(350, 30, 25))

kimminsu.add_history(WorkHistory("가온게임즈", "사원", 2015, 2018))
kimminsu.add_history(WorkHistory("별빛소프트", "대리", 2018, 2022))
leejia.add_history(WorkHistory("해솔데이터", "사원", 2012, 2016))
leejia.add_history(WorkHistory("구름클라우드", "과장", 2016, 2020))
leejia.add_history(WorkHistory("미래AI랩", "차장", 2020, 2023))

employees = [kimminsu, parkhaneul, leejia]

print("=" * 70)
print("이름", "부서", "경력", "총액", "세금", "실수령액", sep="\t")
for emp in employees:
    print(emp.to_string())

print()
print("=" * 70)
print("\t  근 무 이 력")
# 1:n 처리방법.
for emp in employees:
    print(f"[{emp.name}] 총 경력 {emp.get_career()}년")
    if len(emp.histories) == 0:
        print("이력 없음(신입)")
    for h in emp.histories:
        print(" " + h.to_string())
