# 퀘스트 1. 세계의 기초 만들기 (상속)

# 모든 게임 객체의 부모
class GameObject:
    def __init__(self, name):
        self.name = name

# 체력만 담당. Monster, Character가 속성으로 가진다. (has-a)
class HP:
    def __init__(self, max_hp):
        self.max_hp = max_hp
        self.current = max_hp    # 처음엔 꽉 찬 체력

    def damage(self, amount):
        self.current = max(self.current - amount, 0)    # self.current 속성에. 깎은 값과 0 중 큰 값 저장, 0 아래로 안 내려감

    def heal_full(self):
        self.current = self.max_hp

    def is_alive(self):
        return self.current > 0

# 모든 아이템의 부모
class Item:
    def __init__(self, name):
        self.name = name

# 몬스터는 게임 객체다. (is-a) + HP, Element, 드롭 Item을 속성으로 가진다. (has-a)
class Monster(GameObject):
    def __init__(self, name, max_hp, element, exp_reward, drop=None):
        super().__init__(name)
        self.hp = HP(max_hp)            # self.hp 속성에. HP 클래스로 체력 객체 만들어 저장
        self.element = element          # Element 객체
        self.exp_reward = exp_reward    # 처치하면 주는 경험치
        self.drop = drop                # 드롭 아이템, 없으면 None

# Element, Weapon은 아래 퀘스트 2에 있음. Slime() 객체를 만들 때 찾아서 순서 상관없음.
class Slime(Monster):
    def __init__(self):
        super().__init__("슬라임", 40, Element("풀"), 60, Weapon("물의 창", 25, Element("물")))

class Golem(Monster):
    def __init__(self):
        super().__init__("골렘", 120, Element("풀"), 90, Item("강화석"))

class Dragon(Monster):
    def __init__(self):
        super().__init__("레드 드래곤", 300, Element("불"), 500)    # drop은 안 넣어서 기본값 None

# 퀘스트 2. 재미 요소 ① 속성 상성

# 속성 이름과 상성 배율만 담당
class Element:
    STRONG = {"불": "풀", "풀": "물", "물": "불"}    # 클래스 변수. 왼쪽이 오른쪽한테 강함, 모든 Element 객체가 같이 씀

    def __init__(self, name):
        self.name = name

    def multiplier(self, target):
        if Element.STRONG[self.name] == target.name:      # 내가 이기는 속성이면
            rate = 2.0
        elif Element.STRONG[target.name] == self.name:    # 상대가 나를 이기는 속성이면
            rate = 0.5
        else:
            rate = 1.0
        return rate

# 무기는 아이템이다. (is-a) + Element를 속성으로 가진다. (has-a)
class Weapon(Item):
    def __init__(self, name, power, element):
        super().__init__(name)
        self.power = power
        self.element = element    # Element 객체
        self.enhance = 0          # 강화 단계

    def upgrade(self):
        self.enhance += 1
        self.power += 5

    def __str__(self):
        text = f"{self.name}[{self.element.name}]"
        if self.enhance > 0:
            text = f"+{self.enhance} " + text    # 강화했으면 앞에 +단계 붙임
        return text

print("=" * 50)
print("퀘스트 2. 속성 상성 확인")
fire = Element("불")
print(fire.multiplier(Element("풀")), fire.multiplier(Element("물")), fire.multiplier(Element("불")))

# ⭐ 퀘스트 3. 재미 요소 ② 레벨 업

# 레벨과 경험치만 담당
class Level:
    def __init__(self):
        self.level = 1
        self.exp = 0

    def need(self):
        return self.level * 100

    def gain(self, amount):
        self.exp += amount
        up = 0
        while self.exp >= self.need():    # 남은 경험치로 또 오를 수 있으면 계속 반복, 연속 레벨 업
            self.exp -= self.need()       # 레벨 올리기 전에 빼야 지금 레벨 기준으로 뺌
            self.level += 1
            up += 1
        return up

print("=" * 50)
print("퀘스트 3. 레벨 업 확인")
lv = Level()
print(lv.gain(150), lv.level, lv.exp)
print(lv.gain(500), lv.level, lv.exp)

# 퀘스트 4. 재미 요소 ③ 드롭 · 장비 교체 · 강화

# 아이템 목록만 담당. 칸 수 제한 있음
class Inventory:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = []

    def add(self, item):
        if len(self.items) >= self.capacity:    # 꽉 찼으면 못 넣음
            return False
        self.items.append(item)
        return True

    def take(self, name):
        for item in self.items:
            if item.name == name:
                self.items.remove(item)    # self.items 리스트에서. 찾은 item 빼고 돌려줌
                return item
        return None

# 캐릭터는 게임 객체다. (is-a) + HP, Weapon, Level, Inventory를 속성으로 가진다. (has-a)
class Character(GameObject):
    def __init__(self, name, max_hp, weapon):
        super().__init__(name)
        self.hp = HP(max_hp)
        self.weapon = weapon              # Weapon 객체, 속성은 무기 따라감
        self.level = Level()
        self.inventory = Inventory(5)     # 5칸

    # attack() 흐름: 공격 → 피해 → 처치했으면 경험치 → 레벨 업했으면 최대 HP 늘리고 회복 → 드롭 줍기
    def attack(self, target):
        if not target.hp.is_alive():
            return [f"{target.name}: 이미 쓰러짐"]    # 쓰러진 몬스터를 또 때려서 경험치 두 번 받는 것 막음

        log = []

        # ① 속성 상성으로 피해 계산
        rate = self.weapon.element.multiplier(target.element)    # rate 변수에. 내 무기 속성과 몬스터 속성으로 배율 구함
        dmg = int(self.weapon.power * rate)
        target.hp.damage(dmg)
        log.append(f"{self.name}의 {self.weapon} 공격! {target.name}에게 {dmg} 피해 (x{rate})")    # {self.weapon}은 Weapon의 __str__ 결과
        if target.hp.is_alive():
            return log    # 아직 살아 있으면 여기서 끝

        # ② 처치 → 경험치
        log.append(f"{target.name} 처치! EXP +{target.exp_reward}")
        up = self.level.gain(target.exp_reward)    # up 변수에. 오른 레벨 수 저장

        # ③ 레벨 업 → 최대 HP +20(레벨당), 완전 회복
        if up > 0:
            self.hp.max_hp += 20 * up
            self.hp.heal_full()
            log.append(f"레벨 업! Lv.{self.level.level} (최대 HP {self.hp.max_hp})")

        # ④ 드롭 아이템 줍기
        if target.drop is not None:
            if self.inventory.add(target.drop):
                log.append(f"'{target.drop.name}' 획득!")
            else:
                log.append(f"인벤토리가 꽉 차서 '{target.drop.name}' 못 주움")
        return log

    def equip(self, name):
        item = self.inventory.take(name)
        if not isinstance(item, Weapon):    # 없거나(None) 무기가 아니면 못 낌
            if item is not None:
                self.inventory.add(item)    # 무기가 아닌 걸 꺼냈으면 도로 넣음
            return False
        self.inventory.add(self.weapon)     # 쓰던 무기는 인벤토리로
        self.weapon = item
        return True

    def upgrade_weapon(self):
        stone = self.inventory.take("강화석")    # stone 변수에. 인벤토리에서 강화석 1개 꺼냄, 없으면 None
        if stone is None:
            return False
        self.weapon.upgrade()
        return True

# 전사는 캐릭터다. (is-a) 체력 150, 화염검[불] 30으로 시작
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, 150, Weapon("화염검", 30, Element("불")))

# 퀘스트 5. 최종 보스 레이드

print("=" * 50)
print("퀘스트 5. 최종 보스 레이드")
hero = Warrior("아서")

# 1) 슬라임 사냥
for line in hero.attack(Slime()):
    print(line)
print([i.name for i in hero.inventory.items])
print("---")

# 2) 골렘 사냥 (쓰러질 때까지 공격)
golem = Golem()
while golem.hp.is_alive():
    for line in hero.attack(golem):
        print(line)
print("---")

# 3) 보스전 준비: 무기 교체 + 강화
print(hero.equip("물의 창"), hero.weapon, [i.name for i in hero.inventory.items])
print(hero.upgrade_weapon(), hero.weapon, hero.weapon.power)
print("---")

# 4) 보스전
boss = Dragon()
turn = 0
while boss.hp.is_alive():
    turn += 1
    hero.attack(boss)
print(f"{turn}턴 만에 보스 처치! Lv.{hero.level.level}, EXP {hero.level.exp}")

print("=" * 50)
print("토론 1. 화염검 그대로 보스전")
test_hero = Warrior("아서")    # test_hero 변수에. 무기 안 바꾼 새 전사 만듦, 위 hero는 건드리지 않음
test_boss = Dragon()
turn = 0
while test_boss.hp.is_alive():
    turn += 1
    test_hero.attack(test_boss)
print(f"화염검[불]: {turn}턴, +1 물의 창[물]: 5턴")
