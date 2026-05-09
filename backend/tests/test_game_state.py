import unittest
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Backend.game_state import GameState
from Backend.constants import TileType

class TestGameState(unittest.TestCase):
    
    def setUp(self):
        """设置测试环境"""
        self.game_state = GameState()
    
    def test_initialization(self):
        """测试游戏状态初始化"""
        self.assertEqual(self.game_state.current_floor, 0)
        self.assertFalse(self.game_state.game_over)
        self.assertFalse(self.game_state.game_won)
        self.assertEqual(self.game_state.message, "")
        # 检查地图是否初始化
        self.assertGreater(len(self.game_state.maps), 0)
    
    def test_get_current_map(self):
        """测试获取当前楼层地图"""
        current_map = self.game_state.get_current_map()
        self.assertIsInstance(current_map, list)
        self.assertGreater(len(current_map), 0)
    
    def test_get_tile(self):
        """测试获取地图块类型"""
        # 测试有效坐标
        tile = self.game_state.get_tile(0, 0)
        self.assertIsInstance(tile, int)
        
        # 测试无效坐标（应该返回墙）
        tile = self.game_state.get_tile(-1, -1)
        self.assertEqual(tile, TileType.WALL)
    
    def test_set_tile(self):
        """测试设置地图块类型"""
        # 测试有效坐标
        self.game_state.set_tile(1, 1, TileType.EMPTY)
        self.assertEqual(self.game_state.get_tile(1, 1), TileType.EMPTY)
    
    def test_change_floor(self):
        """测试切换楼层"""
        initial_floor = self.game_state.current_floor
        
        # 测试上楼
        success = self.game_state.change_floor(1)
        if success:
            self.assertEqual(self.game_state.current_floor, initial_floor + 1)
        
        # 测试下楼
        success = self.game_state.change_floor(-1)
        if success:
            self.assertEqual(self.game_state.current_floor, initial_floor)
    
    def test_reset(self):
        """测试重置游戏状态"""
        # 修改游戏状态
        self.game_state.current_floor = 2
        self.game_state.game_over = True
        self.game_state.game_won = True
        self.game_state.message = "Test message"
        
        # 重置
        self.game_state.reset()
        
        # 验证是否重置为初始状态
        self.assertEqual(self.game_state.current_floor, 0)
        self.assertFalse(self.game_state.game_over)
        self.assertFalse(self.game_state.game_won)
        self.assertEqual(self.game_state.message, "")
    
    def test_to_dict(self):
        """测试转换为字典"""
        state_dict = self.game_state.to_dict()
        self.assertIn("player", state_dict)
        self.assertEqual(state_dict["current_floor"], self.game_state.current_floor)
        self.assertEqual(state_dict["game_over"], self.game_state.game_over)
        self.assertEqual(state_dict["game_won"], self.game_state.game_won)
    
    def test_from_dict(self):
        """测试从字典恢复"""
        test_dict = {
            "player": self.game_state.player.to_dict(),
            "current_floor": 1,
            "maps": self.game_state.maps,
            "game_over": True,
            "game_won": False
        }
        self.game_state.from_dict(test_dict)
        self.assertEqual(self.game_state.current_floor, test_dict["current_floor"])
        self.assertEqual(self.game_state.game_over, test_dict["game_over"])
        self.assertEqual(self.game_state.game_won, test_dict["game_won"])

if __name__ == '__main__':
    unittest.main()
