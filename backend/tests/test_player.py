import unittest
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Backend.player import Player

class TestPlayer(unittest.TestCase):
    
    def setUp(self):
        """设置测试环境"""
        self.player = Player()
    
    def test_initialization(self):
        """测试玩家初始化"""
        self.assertEqual(self.player.hp, 500)
        self.assertEqual(self.player.attack, 10)
        self.assertEqual(self.player.defense, 10)
        self.assertEqual(self.player.gold, 0)
        self.assertEqual(self.player.x, 0)
        self.assertEqual(self.player.y, 0)
        self.assertEqual(self.player.keys, {"yellow": 1, "blue": 1, "red": 0})
    
    def test_set_position(self):
        """测试设置玩家位置"""
        self.player.set_position(5, 10)
        self.assertEqual(self.player.x, 5)
        self.assertEqual(self.player.y, 10)
    
    def test_add_hp(self):
        """测试增加生命值"""
        initial_hp = self.player.hp
        self.player.add_hp(100)
        self.assertEqual(self.player.hp, initial_hp + 100)
    
    def test_take_damage(self):
        """测试受到伤害"""
        initial_hp = self.player.hp
        damage = 50
        self.player.take_damage(damage)
        self.assertEqual(self.player.hp, initial_hp - damage)
    
    def test_is_alive(self):
        """测试玩家是否存活"""
        self.assertTrue(self.player.is_alive())
        # 使玩家死亡
        self.player.take_damage(1000)  # 超过初始生命值
        self.assertFalse(self.player.is_alive())
    
    def test_add_attack(self):
        """测试增加攻击力"""
        initial_attack = self.player.attack
        self.player.add_attack(5)
        self.assertEqual(self.player.attack, initial_attack + 5)
    
    def test_add_defense(self):
        """测试增加防御力"""
        initial_defense = self.player.defense
        self.player.add_defense(5)
        self.assertEqual(self.player.defense, initial_defense + 5)
    
    def test_add_gold(self):
        """测试增加金币"""
        initial_gold = self.player.gold
        self.player.add_gold(100)
        self.assertEqual(self.player.gold, initial_gold + 100)
    
    def test_add_key(self):
        """测试增加钥匙"""
        initial_yellow_keys = self.player.keys["yellow"]
        self.player.add_key("yellow")
        self.assertEqual(self.player.keys["yellow"], initial_yellow_keys + 1)
    
    def test_use_key(self):
        """测试使用钥匙"""
        # 测试使用存在的钥匙
        initial_yellow_keys = self.player.keys["yellow"]
        self.assertTrue(self.player.use_key("yellow"))
        self.assertEqual(self.player.keys["yellow"], initial_yellow_keys - 1)
        
        # 测试使用不存在的钥匙
        self.player.keys["red"] = 0  # 确保没有红钥匙
        self.assertFalse(self.player.use_key("red"))
    
    def test_reset(self):
        """测试重置玩家状态"""
        # 修改玩家状态
        self.player.set_position(5, 10)
        self.player.add_hp(100)
        self.player.add_attack(5)
        self.player.add_defense(5)
        self.player.add_gold(100)
        self.player.add_key("yellow")
        
        # 重置
        self.player.reset()
        
        # 验证是否重置为初始状态
        self.assertEqual(self.player.hp, 500)
        self.assertEqual(self.player.attack, 10)
        self.assertEqual(self.player.defense, 10)
        self.assertEqual(self.player.gold, 0)
        self.assertEqual(self.player.x, 0)
        self.assertEqual(self.player.y, 0)
        self.assertEqual(self.player.keys, {"yellow": 1, "blue": 1, "red": 0})
    
    def test_to_dict(self):
        """测试转换为字典"""
        self.player.set_position(5, 10)
        player_dict = self.player.to_dict()
        self.assertEqual(player_dict["hp"], self.player.hp)
        self.assertEqual(player_dict["attack"], self.player.attack)
        self.assertEqual(player_dict["defense"], self.player.defense)
        self.assertEqual(player_dict["gold"], self.player.gold)
        self.assertEqual(player_dict["x"], self.player.x)
        self.assertEqual(player_dict["y"], self.player.y)
        self.assertEqual(player_dict["keys"], self.player.keys)
    
    def test_from_dict(self):
        """测试从字典恢复"""
        test_dict = {
            "hp": 600,
            "attack": 20,
            "defense": 15,
            "gold": 200,
            "x": 8,
            "y": 12,
            "keys": {"yellow": 3, "blue": 2, "red": 1}
        }
        self.player.from_dict(test_dict)
        self.assertEqual(self.player.hp, test_dict["hp"])
        self.assertEqual(self.player.attack, test_dict["attack"])
        self.assertEqual(self.player.defense, test_dict["defense"])
        self.assertEqual(self.player.gold, test_dict["gold"])
        self.assertEqual(self.player.x, test_dict["x"])
        self.assertEqual(self.player.y, test_dict["y"])
        self.assertEqual(self.player.keys, test_dict["keys"])

if __name__ == '__main__':
    unittest.main()
