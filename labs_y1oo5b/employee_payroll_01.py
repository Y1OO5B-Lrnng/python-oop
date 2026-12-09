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

# 사원정보 + Salary 객체를 속성으로 가진다. (has-a)
class Employee:
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary

    def to_string(self):
        return (f"{self.name}\t{self.dept}\t"
                f"{self.salary.get_total()}\t"
                f"{self.salary.get_tax()}\t"
                f"{self.salary.get_net()}")

employees = [
    Employee("김민수", "기획팀", Salary(300, 50, 20)),
    Employee("박하늘", "마케팅팀", Salary(320, 40, 30)),
]

print("이름", "부서", "총액", "세금", "실수령액", sep="\t")
for emp in employees:
    print(emp.to_string())
