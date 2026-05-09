import unittest
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Backend.game_state import GameState
from Backend.game_logic import GameLogic
from Backend.constants import TileType

class TestGameLogic(unittest.TestCase):
    
    def setUp(self):
        """设置测试环境"""
        self.game_state = GameState()
        self.game_logic = GameLogic(self.game_state)
    
    def test_move_player_to_empty(self):
        """测试移动到空地"""
        # 找到一个空地
        for y, row in enumerate(self.game_state.get_current_map()):
            for x, tile in enumerate(row):
                if tile == TileType.EMPTY:
                    # 移动玩家到这个位置
                    self.game_state.player.set_position(x-1, y)
                    success = self.game_logic.move_player(1, 0)
                    self.assertTrue(success)
                    self.assertEqual(self.game_state.player.x, x)
                    self.assertEqual(self.game_state.player.y, y)
                    return
    
    def test_move_player_to_wall(self):
        """测试移动到墙壁"""
        # 找到一个墙壁
        for y, row in enumerate(self.game_state.get_current_map()):
            for x, tile in enumerate(row):
                if tile == TileType.WALL:
                    # 移动玩家到墙壁旁边
                    self.game_state.player.set_position(x-1, y)
                    success = self.game_logic.move_player(1, 0)
                    self.assertFalse(success)
                    self.assertEqual(self.game_state.player.x, x-1)
                    self.assertEqual(self.game_state.player.y, y)
                    return
    
    def test_calculate_battle(self):
        """测试战斗计算"""
        # 测试可以战胜的情况
        damage = self.game_logic.calculate_battle(50, 15, 2)  # 史莱姆
        self.assertIsInstance(damage, int)
        self.assertGreaterEqual(damage, 0)
        
        # 测试无法战胜的情况（玩家攻击力低于怪物防御力）
        damage = self.game_logic.calculate_battle(50, 15, 20)  # 怪物防御高于玩家攻击
        self.assertIsNone(damage)
        
        # 测试无法存活的情况
        damage = self.game_logic.calculate_battle(1000, 100, 0)  # 高伤害怪物
        self.assertIsNone(damage)
    
    def test_get_battle_preview(self):
        """测试战斗预览"""
        preview = self.game_logic.get_battle_preview(TileType.MONSTER_SLIME)
        self.assertIsInstance(preview, dict)
        self.assertIn("name", preview)
        self.assertIn("hp", preview)
        self.assertIn("attack", preview)
        self.assertIn("defense", preview)
        self.assertIn("gold", preview)
        self.assertIn("damage", preview)
        self.assertIn("can_win", preview)
    
    def test_get_all_monsters_preview(self):
        """测试获取所有怪物预览"""
        previews = self.game_logic.get_all_monsters_preview()
        self.assertIsInstance(previews, list)
        self.assertGreater(len(previews), 0)

if __name__ == '__main__':
    unittest.main()
