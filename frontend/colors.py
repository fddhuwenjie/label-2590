"""颜色和样式定义"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Backend.constants import TileType

# 地图块颜色定义
TILE_COLORS = {
    TileType.EMPTY: "#3a3a3a",
    TileType.WALL: "#2d2d2d",
    TileType.PLAYER_START: "#3a3a3a",

    # 楼梯
    TileType.STAIR_UP: "#D2691E",
    TileType.STAIR_DOWN: "#8B4513",

    # 门
    TileType.DOOR_YELLOW: "#FFD700",
    TileType.DOOR_BLUE: "#1E90FF",
    TileType.DOOR_RED: "#DC143C",

    # 钥匙
    TileType.KEY_YELLOW: "#FFD700",
    TileType.KEY_BLUE: "#1E90FF",
    TileType.KEY_RED: "#DC143C",

    # 道具
    TileType.POTION_RED: "#FF4444",
    TileType.POTION_BLUE: "#4444FF",
    TileType.GEM_RED: "#FF1493",
    TileType.GEM_BLUE: "#00BFFF",
    TileType.SWORD: "#C0C0C0",
    TileType.SHIELD: "#CD853F",
    TileType.GOLD_SMALL: "#FFD700",
    TileType.GOLD_BIG: "#FF8C00",

    # 怪物 - 使用更鲜明的颜色区分
    TileType.MONSTER_SLIME: "#32CD32",      # 酸橙绿
    TileType.MONSTER_BAT: "#9932CC",        # 深紫
    TileType.MONSTER_SKELETON: "#E0E0E0",   # 浅灰白
    TileType.MONSTER_ORC: "#006400",        # 深绿
    TileType.MONSTER_WIZARD: "#FF00FF",     # 品红
    TileType.MONSTER_KNIGHT: "#4682B4",     # 钢蓝
    TileType.MONSTER_BOSS: "#8B0000",       # 暗红
}

# 玩家颜色
PLAYER_COLOR = "#00BFFF"

# UI颜色
UI_COLORS = {
    "bg": "#1a1a2e",
    "panel": "#16213e",
    "text": "#eaeaea",
    "highlight": "#e94560",
    "button": "#0f3460",
    "button_hover": "#1a5276",
    "border": "#e94560",
}
