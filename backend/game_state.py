"""游戏状态类定义"""
import json
from .player import Player
from .map_data import get_floor_data, get_floor_count, MAP_WIDTH, MAP_HEIGHT
from .constants import TileType

class GameState:
    """游戏状态类，管理整个游戏的状态"""
    
    def __init__(self):
        self.player = Player()
        self.current_floor = 0
        self.maps = []  # 存储所有楼层的当前状态
        self.game_over = False
        self.game_won = False
        self.message = ""  # 游戏消息
        self.init_maps()
    
    def init_maps(self):
        """初始化所有楼层地图"""
        self.maps = []
        for i in range(get_floor_count()):
            self.maps.append(get_floor_data(i))
        self._find_player_start()
    
    def _find_player_start(self):
        """查找玩家起始位置"""
        for y, row in enumerate(self.maps[0]):
            for x, tile in enumerate(row):
                if tile == TileType.PLAYER_START:
                    self.player.set_position(x, y)
                    self.maps[0][y][x] = TileType.EMPTY
                    return
    
    def get_current_map(self) -> list:
        """获取当前楼层地图"""
        return self.maps[self.current_floor]
    
    def get_tile(self, x: int, y: int) -> int:
        """获取指定位置的地图块类型"""
        if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
            return self.maps[self.current_floor][y][x]
        return TileType.WALL
    
    def set_tile(self, x: int, y: int, tile_type: int):
        """设置指定位置的地图块类型"""
        if 0 <= x < MAP_WIDTH and 0 <= y < MAP_HEIGHT:
            self.maps[self.current_floor][y][x] = tile_type
    
    def change_floor(self, direction: int):
        """切换楼层 direction: 1=上楼, -1=下楼"""
        new_floor = self.current_floor + direction
        if 0 <= new_floor < get_floor_count():
            self.current_floor = new_floor
            # 在新楼层找到对应的楼梯位置
            target_stair = TileType.STAIR_DOWN if direction > 0 else TileType.STAIR_UP
            for y, row in enumerate(self.maps[new_floor]):
                for x, tile in enumerate(row):
                    if tile == target_stair:
                        self.player.set_position(x, y)
                        return True
        return False
    
    def reset(self):
        """重置游戏状态"""
        self.player.reset()
        self.current_floor = 0
        self.game_over = False
        self.game_won = False
        self.message = ""
        self.init_maps()
    
    def to_dict(self) -> dict:
        """转换为字典（用于存档）"""
        return {
            "player": self.player.to_dict(),
            "current_floor": self.current_floor,
            "maps": self.maps,
            "game_over": self.game_over,
            "game_won": self.game_won
        }
    
    def from_dict(self, data: dict):
        """从字典恢复（用于读档）"""
        self.player.from_dict(data.get("player", {}))
        self.current_floor = data.get("current_floor", 0)
        self.maps = data.get("maps", [])
        self.game_over = data.get("game_over", False)
        self.game_won = data.get("game_won", False)
        if not self.maps:
            self.init_maps()
