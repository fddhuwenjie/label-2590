"""数据库管理模块 - SQLite存档系统"""
import sqlite3
import json
import os
from datetime import datetime
from typing import Optional, List, Dict

DB_PATH = os.path.join(os.path.dirname(__file__), 'saves', 'mota.db')

class Database:
    """数据库管理类"""
    
    def __init__(self):
        self._ensure_dir()
        self._init_db()
    
    def _ensure_dir(self):
        """确保存档目录存在"""
        save_dir = os.path.dirname(DB_PATH)
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
    
    def _get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_db(self):
        """初始化数据库表"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # 创建存档表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS saves (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slot_name TEXT NOT NULL UNIQUE,
                player_data TEXT NOT NULL,
                current_floor INTEGER NOT NULL,
                map_state TEXT NOT NULL,
                game_over INTEGER DEFAULT 0,
                game_won INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # 创建设置表
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_game(self, slot_name: str, game_state) -> bool:
        """
        保存游戏
        slot_name: 存档槽名称
        game_state: GameState对象
        """
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            player_data = json.dumps(game_state.player.to_dict())
            map_state = json.dumps(game_state.maps)
            
            # 使用REPLACE实现插入或更新
            cursor.execute('''
                INSERT OR REPLACE INTO saves 
                (slot_name, player_data, current_floor, map_state, game_over, game_won, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                slot_name,
                player_data,
                game_state.current_floor,
                map_state,
                1 if game_state.game_over else 0,
                1 if game_state.game_won else 0,
                datetime.now().isoformat()
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"保存失败: {e}")
            return False
    
    def load_game(self, slot_name: str) -> Optional[Dict]:
        """
        加载游戏
        返回: 游戏数据字典，如果不存在返回None
        """
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM saves WHERE slot_name = ?
            ''', (slot_name,))
            
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    "player": json.loads(row["player_data"]),
                    "current_floor": row["current_floor"],
                    "maps": json.loads(row["map_state"]),
                    "game_over": bool(row["game_over"]),
                    "game_won": bool(row["game_won"])
                }
            return None
        except Exception as e:
            print(f"加载失败: {e}")
            return None
    
    def get_save_list(self) -> List[Dict]:
        """获取所有存档列表"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT slot_name, current_floor, updated_at 
                FROM saves 
                ORDER BY updated_at DESC
            ''')
            
            rows = cursor.fetchall()
            conn.close()
            
            return [
                {
                    "slot_name": row["slot_name"],
                    "floor": row["current_floor"] + 1,
                    "time": row["updated_at"]
                }
                for row in rows
            ]
        except Exception as e:
            print(f"获取存档列表失败: {e}")
            return []
    
    def delete_save(self, slot_name: str) -> bool:
        """删除存档"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM saves WHERE slot_name = ?', (slot_name,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"删除存档失败: {e}")
            return False
    
    def has_saves(self) -> bool:
        """检查是否有存档"""
        saves = self.get_save_list()
        return len(saves) > 0
    
    def get_setting(self, key: str, default: str = "") -> str:
        """获取设置"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT value FROM settings WHERE key = ?', (key,))
            row = cursor.fetchone()
            conn.close()
            
            return row["value"] if row else default
        except:
            return default
    
    def set_setting(self, key: str, value: str) -> bool:
        """保存设置"""
        try:
            conn = self._get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)
            ''', (key, value))
            
            conn.commit()
            conn.close()
            return True
        except:
            return False
