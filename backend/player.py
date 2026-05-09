"""玩家类定义"""

class Player:
    """玩家类，封装玩家属性和行为"""
    
    def __init__(self):
        self.reset()
    
    def reset(self):
        """重置玩家属性到初始状态"""
        self.x = 0
        self.y = 0
        self.hp = 500
        self.attack = 10
        self.defense = 10
        self.gold = 0
        self.keys = {
            "yellow": 1,
            "blue": 1,
            "red": 0
        }
    
    def set_position(self, x: int, y: int):
        """设置玩家位置"""
        self.x = x
        self.y = y
    
    def add_key(self, key_type: str):
        """添加钥匙"""
        if key_type in self.keys:
            self.keys[key_type] += 1
    
    def use_key(self, key_type: str) -> bool:
        """使用钥匙，返回是否成功"""
        if key_type in self.keys and self.keys[key_type] > 0:
            self.keys[key_type] -= 1
            return True
        return False
    
    def has_key(self, key_type: str) -> bool:
        """检查是否有指定钥匙"""
        return self.keys.get(key_type, 0) > 0
    
    def add_hp(self, value: int):
        """增加生命值"""
        self.hp += value
    
    def add_attack(self, value: int):
        """增加攻击力"""
        self.attack += value
    
    def add_defense(self, value: int):
        """增加防御力"""
        self.defense += value
    
    def add_gold(self, value: int):
        """增加金币"""
        self.gold += value
    
    def take_damage(self, damage: int):
        """受到伤害"""
        self.hp -= damage
    
    def is_alive(self) -> bool:
        """检查是否存活"""
        return self.hp > 0
    
    def to_dict(self) -> dict:
        """转换为字典（用于存档）"""
        return {
            "x": self.x,
            "y": self.y,
            "hp": self.hp,
            "attack": self.attack,
            "defense": self.defense,
            "gold": self.gold,
            "keys": self.keys.copy()
        }
    
    def from_dict(self, data: dict):
        """从字典恢复（用于读档）"""
        self.x = data.get("x", 0)
        self.y = data.get("y", 0)
        self.hp = data.get("hp", 500)
        self.attack = data.get("attack", 10)
        self.defense = data.get("defense", 10)
        self.gold = data.get("gold", 0)
        self.keys = data.get("keys", {"yellow": 1, "blue": 1, "red": 0})
