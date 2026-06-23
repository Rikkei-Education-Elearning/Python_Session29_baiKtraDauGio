from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self,base_hp: int):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        return self.__base_hp + other.__base_hp

class MagicalStance():
    def attack_enemy(self):
        return 150
    
class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5
    
class Spellblade(MagicalStance,Warrior):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        warrior_damage = Warrior.attack_enemy(self) 
        spell_damage = MagicalStance.attack_enemy(self)
        return warrior_damage + spell_damage
    
class VolcanoZone():
    def active_buff():
        print("đã buff sức mạnh!!!")

def apply_battleground_effect(environment: VolcanoZone, character:BaseCharacter):
    environment.active_buff()

def calculate_total_team_hp(team):
    result = 0
    for hero in team: 
        result += int(hero.base_hp)
    return result

current_hero = None
team = []
while True:
    print("RGP GAME CORE MENU".center(30,"="))
    print("1. khởi tạo Ma kiếm sĩ Spellblade và xem cấu trúc MRO")
    print("2. Ra lệnh tấn công & kích hoạt chiến trường")
    choice = input("Chọn chức năng (1-2): ")
    match choice:
        case "1":
            base_hp = input("Nhập lượng máu cơ bản (HP): ")
            strength = input("Nhập chỉ số sức mạnh (Strength): ")
            
            current_hero = Spellblade(base_hp, int(strength))
            team.append(current_hero)
            print("[Thành công]: Khởi tạo nhân vật spellblade thành công!")
            mro_names = [cls.__name__ for cls in Spellblade.__mro__]
            print("[MRO Architecture]:", " -> ".join(mro_names))
            print(f"[Overloading __add__]: tổng HP tích lũy đội hình: {calculate_total_team_hp(team)}")

        case "2":
            if not current_hero:
                print("chưa có hero, vui lòng tạo hero!")
            else:
                print(f"Spellblade vung kiếm ma thuật gây tổng sát thương: {current_hero.attack_enemy()}DMG")
                apply_battleground_effect(VolcanoZone,current_hero)