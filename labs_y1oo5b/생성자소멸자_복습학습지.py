# 문제 1 (기본) 직사각형 클래스 Rectangle — 실습 1 유사
class Rectangle:
    def __init__(self, width, height, name="사각형"):
        if width < 0:  # width가 음수면
            width = 0  # width 변수에. 0으로 바로잡음
        if height < 0:  # height가 음수면
            height = 0  # height 변수에. 0으로 바로잡음
        self.width = width  # self.width 속성에. 검사한 width 저장
        self.height = height  # self.height 속성에. 검사한 height 저장
        self.name = name  # self.name 속성에. 받은 name 저장, 안 넣으면 "사각형"

    def get_area(self):
        return self.width * self.height  # 가로 × 세로 리턴

    def get_perimeter(self):
        return 2 * (self.width + self.height)  # 2 × (가로 + 세로) 리턴

    def get_name(self):
        return self.name  # self.name 속성 리턴

    def __del__(self):
        print(f"{self.name} is deleted")

r1 = Rectangle(10, 5)
r2 = Rectangle(-3, 1, name="잘못된사각형")
print(r1.get_area(), r1.get_perimeter(), r1.get_name())
print(r2.get_area(), r2.get_perimeter(), r2.get_name())
del r1
del r2

import io, contextlib
def _run(f):
    """f() 실행 중 print 된 내용을 문자열로 돌려주는 채점 도우미"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        f()
    return buf.getvalue()

# 🧪 자동 채점 (수정하지 마세요)
_r = Rectangle(4, 3)
assert _r.get_name() == "사각형", "name 기본값 확인"
assert _r.get_area() == 12 and _r.get_perimeter() == 14
_n = Rectangle(-1, -2, "N")
assert (_n.width, _n.height) == (0, 0), "음수는 0으로!"
def _f():
    global _r
    del _r
assert _run(_f).strip() == "사각형 is deleted", "소멸자 출력 확인"
_k = Rectangle(height=2, width=7, name="K")
assert _k.get_area() == 14, "이름으로 값 넣기도 동작해야 해요"
print("🎉 문제 1 통과!")

# 문제 2 (기본) DB 연결 흉내 내기 DBConnection — 실습 2 유사
class DBConnection:
    def __init__(self, db_name, user="guest"):
        self.db_name = db_name  # self.db_name 속성에. 받은 db_name 저장
        self.user = user  # self.user 속성에. 받은 user 저장, 안 넣으면 "guest"
        self.query_count = 0  # self.query_count 속성에. 0부터 시작
        print(f"[{self.db_name}] {self.user} 접속")

    def query(self, sql):
        self.query_count += 1  # self.query_count 속성에. 1 더함
        return f"[{self.db_name}] '{sql}' 실행 완료 ({self.query_count}번째)"  # print 아니고 문자열 리턴

    def __del__(self):
        print(f"[{self.db_name}] {self.user} 접속 해제 (쿼리 {self.query_count}회)")

conn = DBConnection("shop", user="admin")
print(conn.query("SELECT * FROM item"))
print(conn.query("DELETE FROM cart"))
del conn
guest = DBConnection("test")
del guest

import io, contextlib
def _run(f):
    """f() 실행 중 print 된 내용을 문자열로 돌려주는 채점 도우미"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        f()
    return buf.getvalue()

# 🧪 자동 채점 (수정하지 마세요)
_box = []
assert _run(lambda: _box.append(DBConnection("t"))).strip() == "[t] guest 접속", "생성 메시지 확인"
_c = _box.pop()
assert _c.query_count == 0
assert _c.query("A") == "[t] 'A' 실행 완료 (1번째)", "query 는 print 가 아니라 return!"
_c.query("B"); _c.query("C")
def _f():
    global _c
    del _c
assert _run(_f).strip() == "[t] guest 접속 해제 (쿼리 3회)"
print("🎉 문제 2 통과!")

# 문제 3 (기본) 게임 캐릭터 GameCharacter — 실습 3 유사
class GameCharacter:
    def __init__(self, name, job="전사", hp=100):
        self.name = name  # self.name 속성에. 받은 name 저장
        self.job = job  # self.job 속성에. 받은 job 저장, 안 넣으면 "전사"
        self.hp = hp  # self.hp 속성에. 받은 hp 저장, 안 넣으면 100
        self.inventory = []  # self.inventory 속성에. 객체마다 빈 리스트로 가방 새로 만듦
        print(f"[{self.name}] {self.job}(HP {self.hp}) 등장!")

    def pick(self, item):
        self.inventory.append(item)  # self.inventory 리스트에. item 끝에 추가
        print(f"[{self.name}] {item} 획득!")

    def __del__(self):
        print(f"[{self.name}] 퇴장. 아이템 {len(self.inventory)}개: {self.inventory}")  # len 함수로 inventory 개수 셈

arthur = GameCharacter("아서")  # arthur 변수에. job, hp는 기본값
merlin = GameCharacter("멀린", job="마법사", hp=70)  # merlin 변수에. job, hp 직접 지정
arthur.pick("검")
arthur.pick("방패")
merlin.pick("지팡이")
del arthur  # arthur 변수 삭제
del merlin  # merlin 변수 삭제

import io, contextlib
def _run(f):
    """f() 실행 중 print 된 내용을 문자열로 돌려주는 채점 도우미"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        f()
    return buf.getvalue()

# 🧪 자동 채점 (수정하지 마세요)
_box = []
assert _run(lambda: _box.append(GameCharacter("A"))).strip() == "[A] 전사(HP 100) 등장!"
_a = _box.pop()
_b = GameCharacter("B", hp=50, job="궁수")
assert (_b.job, _b.hp) == ("궁수", 50)
_run(lambda: _a.pick("x"))
assert _a.inventory == ["x"] and _b.inventory == [], "가방이 섞였어요! inventory 는 생성자에서"
def _f():
    global _a
    del _a
assert _run(_f).strip() == "[A] 퇴장. 아이템 1개: ['x']"
print("🎉 문제 3 통과!")

# 심화 1 (난이도 상) 접속자 수 세기 Session — 생성자·소멸자 + 클래스 변수
class Session:
    active = 0
    total_created = 0

    def __init__(self, user):
        self.created = False  # self.created 속성에. 정상 생성 여부, 맨 첫 줄에서 False로 둠
        if user == "":  # user가 빈 문자열이면
            raise ValueError("사용자 이름이 비어 있습니다")  # ValueError 에러 발생, 아래 줄은 실행 안 함
        Session.total_created += 1  # Session 클래스 변수 total_created에. 1 더함
        Session.active += 1  # Session 클래스 변수 active에. 1 더함
        self.user = user  # self.user 속성에. 받은 user 저장
        self.sid = Session.total_created  # self.sid 속성에. 지금까지 만든 수를 세션 번호로 저장
        self.created = True  # self.created 속성에. 끝까지 왔으니 True
        print(f"[로그인] #{self.sid} {self.user} (접속 중: {Session.active})")

    def __del__(self):
        if self.created:  # 정상 생성된 세션만 정리, 실패한 빈 객체는 건너뜀
            Session.active -= 1  # Session 클래스 변수 active에. 1 뺌
            print(f"[로그아웃] #{self.sid} {self.user} (접속 중: {Session.active})")

Session.active = 0; Session.total_created = 0     # (재실행 대비 초기화)
s1 = Session("민수")
s2 = Session("지아")
alias = s1  # 같은 객체에 이름표 2개
del s1  # ①
s2 = Session("하늘")  # ②

def visit():
    guest = Session("손님")
    print("둘러보는 중...")
visit()  # ③

try:
    Session("")  # ④
except ValueError as e:
    print("에러:", e)

print("현재 접속:", Session.active, "/ 누적:", Session.total_created)
del alias  # ⑤

import io, contextlib
def _run(f):
    """f() 실행 중 print 된 내용을 문자열로 돌려주는 채점 도우미"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        f()
    return buf.getvalue()

# 🧪 자동 채점 (수정하지 마세요)
Session.active = 0; Session.total_created = 0
_box = []
_out = _run(lambda: _box.append(Session("A")))
assert _out.strip() == "[로그인] #1 A (접속 중: 1)", _out
_s1 = _box.pop(); _s2 = _s1
def _f1():
    global _s1
    del _s1
assert _run(_f1) == "", "이름표가 남아 있으면 소멸자가 실행되면 안 돼요"
def _bad():
    try:
        Session("")
    except ValueError:
        pass
_out = _run(_bad)
assert Session.active == 1 and Session.total_created == 1, f"실패한 세션이 카운트에 영향을 줬어요 (active={Session.active})"
assert "로그아웃" not in _out, "실패한 세션은 로그아웃 메시지가 없어야 해요"
def _f2():
    global _s2
    del _s2
assert _run(_f2).strip() == "[로그아웃] #1 A (접속 중: 0)"
_run(lambda: (lambda: Session("tmp"))())      # 함수 안 임시 객체 → 바로 소멸
assert Session.active == 0 and Session.total_created == 2
print("🎉 심화 1 통과!")

# 심화 2 (난이도 상) 파일 로거 FileLogger — 진짜 자원 정리하기
class FileLogger:
    def __init__(self, path):
        self.path = path  # self.path 속성에. 받은 path 저장
        self.lines = 0  # self.lines 속성에. 쓴 줄 수 0부터 시작
        self.closed = False  # self.closed 속성에. 처음엔 안 닫힘
        self.file = open(path, "w", encoding="utf-8")  # self.file 속성에. open 함수로 path 파일을 쓰기 모드로 열어 둠
        print(f"[로그 시작] {self.path}")

    def log(self, msg, level="INFO"):
        if self.closed:  # 이미 닫혔으면
            print("이미 닫힌 로거입니다")
            return False  # 기록 못 함
        self.lines += 1  # self.lines 속성에. 1 더함
        self.file.write(f"{self.lines:03d} [{level}] {msg}\n")  # self.file 파일에. 번호 3자리, 레벨, 메시지 한 줄 씀
        return True  # 기록 성공

    def close(self):
        if self.closed:  # 이미 닫혔으면
            return  # 아무것도 안 하고 끝냄, 두 번 불러도 안전
        self.file.close()  # self.file 파일 닫음
        self.closed = True  # self.closed 속성에. 닫혔다고 표시
        print(f"[로그 종료] {self.path} ({self.lines}줄)")

    def __del__(self):
        self.close()  # close 메서드 호출, 이미 닫았으면 아무 출력 없음

    def __enter__(self):
        return self  # with 문의 as 변수에. 로거 자신 넘김

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()  # with 블록 끝나는 순간 close 호출

lg = FileLogger("app.log")
lg.log("서버 시작")
lg.log("메모리 80%", level="WARN")
lg.log("연결 실패", "ERROR")
lg.close()
lg.log("닫은 뒤 기록")          # 닫힌 로거
print("--- del 실행 ---")
del lg                          # 이미 닫았으므로 메시지 없음

print("--- 파일 내용 ---")
print(open("app.log", encoding="utf-8").read(), end="")

auto = FileLogger("auto.log")
auto.log("close 를 깜빡함")
del auto                        # 소멸자가 대신 닫아 줌

import io, contextlib
def _run(f):
    """f() 실행 중 print 된 내용을 문자열로 돌려주는 채점 도우미"""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        f()
    return buf.getvalue()

# 🧪 자동 채점 (수정하지 마세요)
import os
_box = []
assert _run(lambda: _box.append(FileLogger("_t.log"))).strip() == "[로그 시작] _t.log"
_l = _box.pop()
assert _l.log("a") is True and _l.log("b", "DEBUG") is True and _l.lines == 2
assert _run(_l.close).strip() == "[로그 종료] _t.log (2줄)"
assert _run(_l.close) == "", "두 번째 close 는 아무 출력도 없어야 해요"
assert _run(lambda: _l.log("x")).strip() == "이미 닫힌 로거입니다" and _l.lines == 2
def _f1():
    global _l
    del _l
assert _run(_f1) == "", "이미 닫았으면 소멸자에서 또 메시지가 나오면 안 돼요"
assert open("_t.log", encoding="utf-8").read() == "001 [INFO] a\n002 [DEBUG] b\n", "파일 형식 확인"
_m = FileLogger("_t2.log"); _m.log("z")
def _f2():
    global _m
    del _m
assert _run(_f2).strip() == "[로그 종료] _t2.log (1줄)", "close 안 했으면 소멸자가 닫아야 해요"
assert open("_t2.log", encoding="utf-8").read() == "001 [INFO] z\n"
os.remove("_t.log"); os.remove("_t2.log")
print("🎉 심화 2 통과!")

# 🌟 보너스 채점 (with 문)
if hasattr(FileLogger, "__enter__"):
    def _w():
        with FileLogger("_t3.log") as w:
            w.log("in with")
        print("블록 밖")
    assert _run(_w).splitlines()[-2:] == ["[로그 종료] _t3.log (1줄)", "블록 밖"], "with 블록이 끝나는 순간 닫혀야 해요"
    os.remove("_t3.log")
    print("🌟 보너스 통과!")
