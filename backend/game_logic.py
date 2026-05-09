"""游戏逻辑处理类"""
from .game_state import GameState
from .constants import (
    TileType, MONSTER_DATA, ITEM_DATA, 
    DOOR_KEY_MAP, KEY_NAMES
)

class GameLogic:
    """游戏逻辑处理类，处理所有游戏规则"""
    
    def __init__(self, game_state: GameState):
        self.state = game_state
    
    def move_player(self, dx: int, dy: int) -> bool:
        """
        移动玩家
        dx, dy: 移动方向 (-1, 0, 1)
        返回: 是否移动成功
        """
        if self.state.game_over:
            return False
        
        new_x = self.state.player.x + dx
        new_y = self.state.player.y + dy
        
        tile = self.state.get_tile(new_x, new_y)
        
        # 处理不同类型的地图块
        if tile == TileType.WALL:
            self.state.message = "前方是墙壁"
            return False
        
        elif tile == TileType.EMPTY:
            self._do_move(new_x, new_y)
            return True
        
        elif tile in [TileType.STAIR_UP, TileType.STAIR_DOWN]:
            return self._handle_stair(tile)
        
        elif tile in DOOR_KEY_MAP:
            return self._handle_door(new_x, new_y, tile)
        
        elif tile in [TileType.KEY_YELLOW, TileType.KEY_BLUE, TileType.KEY_RED]:
            return self._handle_key(new_x, new_y, tile)
        
        elif tile in ITEM_DATA:
            return self._handle_item(new_x, new_y, tile)
        
        elif tile in MONSTER_DATA:
            return self._handle_monster(new_x, new_y, tile)
        
        return False
    
    def _do_move(self, x: int, y: int):
        """执行移动"""
        self.state.player.set_position(x, y)
        self.state.message = ""
    
    def _handle_stair(self, tile: int) -> bool:
        """处理楼梯"""
        if tile == TileType.STAIR_UP:
            if self.state.change_floor(1):
                self.state.message = f"来到第{self.state.current_floor + 1}层"
                return True
            else:
                self.state.message = "已经是最高层了"
        else:
            if self.state.change_floor(-1):
                self.state.message = f"来到第{self.state.current_floor + 1}层"
                return True
            else:
                self.state.message = "已经是最底层了"
        return False
    
    def _handle_door(self, x: int, y: int, tile: int) -> bool:
        """处理门"""
        key_type = DOOR_KEY_MAP.get(tile)
        key_name_map = {"yellow": "黄", "blue": "蓝", "red": "红"}
        key_name = key_name_map.get(key_type, "")
        
        if key_type and self.state.player.use_key(key_type):
            self.state.set_tile(x, y, TileType.EMPTY)
            self._do_move(x, y)
            self.state.message = f"使用{key_name}钥匙开门"
            return True
        else:
            self.state.message = f"需要{key_name}钥匙"
            return False
    
    def _handle_key(self, x: int, y: int, tile: int) -> bool:
        """处理钥匙"""
        key_map = {
            TileType.KEY_YELLOW: "yellow",
            TileType.KEY_BLUE: "blue",
            TileType.KEY_RED: "red"
        }
        key_type = key_map.get(tile)
        if key_type:
            self.state.player.add_key(key_type)
            self.state.set_tile(x, y, TileType.EMPTY)
            self._do_move(x, y)
            self.state.message = f"获得{KEY_NAMES[tile]}"
            return True
        return False
    
    def _handle_item(self, x: int, y: int, tile: int) -> bool:
        """处理道具"""
        item_info = ITEM_DATA.get(tile)
        if item_info:
            name, attr, value = item_info
            if attr == "hp":
                self.state.player.add_hp(value)
            elif attr == "attack":
                self.state.player.add_attack(value)
            elif attr == "defense":
                self.state.player.add_defense(value)
            elif attr == "gold":
                self.state.player.add_gold(value)
            
            self.state.set_tile(x, y, TileType.EMPTY)
            self._do_move(x, y)
            self.state.message = f"获得{name}"
            return True
        return False
    
    def _handle_monster(self, x: int, y: int, tile: int) -> bool:
        """处理怪物战斗"""
        monster_info = MONSTER_DATA.get(tile)
        if not monster_info:
            return False
        
        name, m_hp, m_atk, m_def, m_gold = monster_info
        
        # 计算战斗结果
        result = self.calculate_battle(m_hp, m_atk, m_def)
        
        if result is None:
            self.state.message = f"无法战胜{name}"
            return False
        
        # 扣除生命值
        self.state.player.take_damage(result)
        
        if not self.state.player.is_alive():
            self.state.game_over = True
            self.state.message = "你被击败了，游戏结束"
            return False
        
        # 获得金币
        self.state.player.add_gold(m_gold)
        self.state.set_tile(x, y, TileType.EMPTY)
        self._do_move(x, y)
        
        # 检查是否击败BOSS
        if tile == TileType.MONSTER_BOSS:
            self.state.game_won = True
            self.state.message = f"击败{name}！恭喜通关！"
        else:
            self.state.message = f"击败{name}，损失{result}点生命"
        
        return True
    
    def calculate_battle(self, m_hp: int, m_atk: int, m_def: int) -> int:
        """
        计算战斗结果
        返回: 玩家损失的生命值，如果无法战胜返回None
        """
        player = self.state.player
        
        # 玩家每回合造成的伤害
        player_damage = player.attack - m_def
        if player_damage <= 0:
            return None  # 无法造成伤害
        
        # 怪物每回合造成的伤害
        monster_damage = m_atk - player.defense
        if monster_damage < 0:
            monster_damage = 0
        
        # 计算需要多少回合击败怪物
        rounds = (m_hp + player_damage - 1) // player_damage
        
        # 玩家受到的总伤害（怪物先攻）
        total_damage = monster_damage * (rounds - 1)
        
        # 检查是否能存活
        if total_damage >= player.hp:
            return None
        
        return total_damage
    
    def get_battle_preview(self, tile: int) -> dict:
        """获取战斗预览信息"""
        monster_info = MONSTER_DATA.get(tile)
        if not monster_info:
            return None
        
        name, m_hp, m_atk, m_def, m_gold = monster_info
        damage = self.calculate_battle(m_hp, m_atk, m_def)
        
        return {
            "name": name,
            "hp": m_hp,
            "attack": m_atk,
            "defense": m_def,
            "gold": m_gold,
            "damage": damage,
            "can_win": damage is not None
        }
    
    def get_all_monsters_preview(self) -> list:
        """获取所有怪物的战斗预览（用于图鉴）"""
        previews = []
        for tile, info in MONSTER_DATA.items():
            preview = self.get_battle_preview(tile)
            if preview:
                preview["tile"] = tile
                previews.append(preview)
        return previews
