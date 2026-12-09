# Salary (급여)
# 급여 항목 보관과 총액·세금·실수령액 계산만 담당
class Salary:
    def __init__(self, base_pay, bonus, overtime):
        self.base_pay = base_pay    # 기본급 (int)
        self.bonus = bonus          # 상여금 (int)
        self.overtime = overtime    # 야근수당 (int)

    def get_total(self):
        pay = self.base_pay + self.bonus + self.overtime
        return pay

    def get_tax(self):
        tax = self.get_total() * 0.1
        return tax

    def get_net(self):
        net = self.get_total() - self.get_tax()
        return net

# WorkHistory (근무이력)
# 이전 직장 한 건의 정보와 근무 연수 계산만 담당
class WorkHistory:
    def __init__(self, company, position, start_year, end_year):
        self.company = company          # 회사명 (str)
        self.position = position        # 직급 (str)
        self.start_year = start_year    # 입사 연도 (int)
        self.end_year = end_year        # 퇴사 연도 (int)

    def get_years(self):
        return self.end_year - self.start_year

    def to_string(self):
        return (f"{self.company}\t{self.position}\t"
                f"{self.start_year}~{self.end_year}\t{self.get_years()}년")

# Employee (사원)
# 사원 정보 보관, 경력 합산 담당. Salary 객체 1개와 WorkHistory 객체 여러 개를 속성으로 가진다. (has-a)
class Employee:
    def __init__(self, name, salary):
        self.name = name        # 사원 이름 (str)
        self.dept = ""          # 부서명. 생성 시 빈 문자열, add_employee()에서 지정 (str)
        self.salary = salary    # 급여 객체 1:1 (Salary)
        self.histories = []     # 근무이력 목록 1:N, 초기값 [] (list[WorkHistory])

    def add_history(self, history):
        self.histories.append(history)

    # 구현 주의: get_career()의 "return total"은 반드시 for 문 밖에 둡니다. 안쪽에 두면 첫 이력만 합산되고, 이력이 없을 때 None을 반환합니다.
    def get_career(self):
        total = 0
        for h in self.histories:
            total += h.get_years()    # total 변수에. 이력마다 근무 연수 더함
        return total

    def to_string(self):
        return (f"{self.name}\t{self.get_career()}년\t"
                f"{self.salary.get_total()}\t"
                f"{self.salary.get_tax()}\t"
                f"{self.salary.get_net()}")

# Department (부서)
# 소속 사원 관리, 부서 단위 집계 담당. Employee 객체 여러 개를 속성으로 가진다. (has-a)
class Department:
    def __init__(self, name):
        self.name = name       # 부서명 (str)
        self.employees = []    # 소속 사원 목록 1:N (list[Employee])

    def add_employee(self, emp):
        emp.dept = self.name
        self.employees.append(emp)

    def get_payroll(self):
        total = 0
        for emp in self.employees:
            total += emp.salary.get_total()    # total 변수에. 사원이 가진 Salary 객체의 총액 더함
        return total

    def get_avg_career(self):
        if len(self.employees) == 0:
            return 0.0
        total = 0
        for emp in self.employees:
            total += emp.get_career()
        return total / len(self.employees)

    def print_members(self):
        print(f"[{self.name}] {len(self.employees)}명 | "
              f"급여 총액 {self.get_payroll()} | 평균 경력 {self.get_avg_career()}년")
        print("  이름", "경력", "총액", "세금", "실수령액", sep="\t")
        for emp in self.employees:
            print("  " + emp.to_string())

# Company (회사)
# 부서 관리, 회사 전체 집계와 보고서 출력 담당. Department 객체 여러 개를 속성으로 가진다. (has-a)
class Company:
    def __init__(self, name):
        self.name = name         # 회사명 (str)
        self.departments = []    # 부서 목록 1:N (list[Department])

    def add_department(self, dept):
        self.departments.append(dept)

    def get_employee_count(self):
        count = 0
        for dept in self.departments:
            count += len(dept.employees)
        return count

    def get_payroll(self):
        total = 0
        for dept in self.departments:
            total += dept.get_payroll()
        return total

    def print_report(self):
        print(f"===== {self.name} 사원 현황 =====")
        for dept in self.departments:
            dept.print_members()
        print(f"전체 사원 {self.get_employee_count()}명 | 전체 급여 총액 {self.get_payroll()}")

# 객체 생성 순서: 아래 단계부터 만듦
# ① Salary를 만들어 Employee(이름, Salary(...))로 사원 생성
kimminsu = Employee("김민수", Salary(300, 50, 20))
leejia = Employee("이지아", Salary(350, 30, 25))
parkhaneul = Employee("박하늘", Salary(320, 40, 30))
choiseojun = Employee("최서준", Salary(280, 60, 10))
jeongdoyun = Employee("정도윤", Salary(300, 70, 15))

# ② add_history(WorkHistory(...))로 근무이력 추가 (신입은 생략)
kimminsu.add_history(WorkHistory("네오소프트", "사원", 2015, 2018))
kimminsu.add_history(WorkHistory("한빛시스템", "대리", 2018, 2022))
leejia.add_history(WorkHistory("데이터랩", "연구원", 2012, 2016))
leejia.add_history(WorkHistory("클라우드원", "선임", 2016, 2020))
leejia.add_history(WorkHistory("넥스트AI", "책임", 2020, 2023))
parkhaneul.add_history(WorkHistory("그린HR", "사원", 2017, 2021))
jeongdoyun.add_history(WorkHistory("브랜드웍스", "사원", 2019, 2022))

# ③ Department(부서명) 생성 후 add_employee()로 사원 배치 → 사원의 dept 자동 지정
dev = Department("개발팀")
dev.add_employee(kimminsu)
dev.add_employee(leejia)
hr = Department("인사팀")
hr.add_employee(parkhaneul)
sales = Department("영업팀")
sales.add_employee(choiseojun)
marketing = Department("마케팅팀")
marketing.add_employee(jeongdoyun)

# ④ Company(회사명) 생성 후 add_department()로 부서 등록
company = Company("블루웨이브")
company.add_department(dev)
company.add_department(hr)
company.add_department(sales)
company.add_department(marketing)

# ⑤ company.print_report() 호출
company.print_report()
