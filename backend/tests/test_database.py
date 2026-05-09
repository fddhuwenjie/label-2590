import unittest
import sys
import os
import tempfile
import shutil

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 修改Database类使用的DB_PATH
from Backend import database
temp_dir = tempfile.mkdtemp()
database.DB_PATH = os.path.join(temp_dir, 'mota.db')

from Backend.database import Database
from Backend.game_state import GameState

class TestDatabase(unittest.TestCase):
    
    def setUp(self):
        """设置测试环境"""
        # 创建临时目录作为存档目录
        self.game_state = GameState()
        self.db = Database()
    
    def tearDown(self):
        """清理测试环境"""
        # 删除临时目录
        shutil.rmtree(os.path.dirname(database.DB_PATH))
    
    def test_save_game(self):
        """测试存档功能"""
        slot_name = "测试存档"
        success = self.db.save_game(slot_name, self.game_state)
        self.assertTrue(success)
        
        # 检查存档是否存在
        save_list = self.db.get_save_list()
        save_names = [save["slot_name"] for save in save_list]
        self.assertIn(slot_name, save_names)
    
    def test_load_game(self):
        """测试读档功能"""
        slot_name = "测试存档"
        
        # 先存档
        self.db.save_game(slot_name, self.game_state)
        
        # 修改游戏状态
        self.game_state.current_floor = 2
        self.game_state.game_over = True
        
        # 读档
        loaded_data = self.db.load_game(slot_name)
        self.assertIsInstance(loaded_data, dict)
        
        # 恢复游戏状态
        self.game_state.from_dict(loaded_data)
        self.assertEqual(self.game_state.current_floor, 0)  # 应该恢复到存档时的状态
        self.assertFalse(self.game_state.game_over)
    
    def test_get_save_list(self):
        """测试获取存档列表"""
        # 存档前
        save_list_before = self.db.get_save_list()
        
        # 存档
        self.db.save_game("存档1", self.game_state)
        self.db.save_game("存档2", self.game_state)
        
        # 存档后
        save_list_after = self.db.get_save_list()
        self.assertGreater(len(save_list_after), len(save_list_before))
        self.assertEqual(len(save_list_after), 2)
    
    def test_has_saves(self):
        """测试是否有存档"""
        # 初始状态
        self.assertFalse(self.db.has_saves())
        
        # 存档后
        self.db.save_game("测试存档", self.game_state)
        self.assertTrue(self.db.has_saves())

if __name__ == '__main__':
    unittest.main()
