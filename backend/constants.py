# 地图元素常量定义
class TileType:
    """地图块类型枚举"""
    EMPTY = 0           # 空地/路径
    WALL = 1            # 墙
    PLAYER_START = 2    # 玩家起始位置
    
    # 楼梯
    STAIR_UP = 10       # 上楼梯
    STAIR_DOWN = 11     # 下楼梯
    
    # 门 (20-29)
    DOOR_YELLOW = 20    # 黄门
    DOOR_BLUE = 21      # 蓝门
    DOOR_RED = 22       # 红门
    
    # 钥匙 (30-39)
    KEY_YELLOW = 30     # 黄钥匙
    KEY_BLUE = 31       # 蓝钥匙
    KEY_RED = 32        # 红钥匙
    
    # 道具 (40-59)
    POTION_RED = 40     # 红药水 (生命+100)
    POTION_BLUE = 41    # 蓝药水 (生命+250)
    GEM_RED = 42        # 红宝石 (攻击+2)
    GEM_BLUE = 43       # 蓝宝石 (防御+2)
    SWORD = 44          # 铁剑 (攻击+10)
    SHIELD = 45         # 铁盾 (防御+10)
    GOLD_SMALL = 46     # 小金币 (金币+50)
    GOLD_BIG = 47       # 大金币 (金币+100)
    
    # 怪物 (100+)
    MONSTER_SLIME = 100      # 史莱姆
    MONSTER_BAT = 101        # 蝙蝠
    MONSTER_SKELETON = 102   # 骷髅
    MONSTER_ORC = 103        # 兽人
    MONSTER_WIZARD = 104     # 法师
    MONSTER_KNIGHT = 105     # 骑士
    MONSTER_BOSS = 106       # BOSS


# 怪物属性定义 {类型: (名称, 生命, 攻击, 防御, 金币)}
MONSTER_DATA = {
    TileType.MONSTER_SLIME: ("史莱姆", 50, 15, 2, 5),
    TileType.MONSTER_BAT: ("蝙蝠", 60, 20, 5, 8),
    TileType.MONSTER_SKELETON: ("骷髅", 80, 25, 10, 12),
    TileType.MONSTER_ORC: ("兽人", 120, 35, 15, 20),
    TileType.MONSTER_WIZARD: ("法师", 100, 50, 20, 30),
    TileType.MONSTER_KNIGHT: ("骑士", 200, 60, 30, 50),
    TileType.MONSTER_BOSS: ("魔王", 500, 100, 50, 200),
}

# 道具效果定义 {类型: (名称, 属性, 数值)}
ITEM_DATA = {
    TileType.POTION_RED: ("红药水", "hp", 100),
    TileType.POTION_BLUE: ("蓝药水", "hp", 250),
    TileType.GEM_RED: ("红宝石", "attack", 2),
    TileType.GEM_BLUE: ("蓝宝石", "defense", 2),
    TileType.SWORD: ("铁剑", "attack", 10),
    TileType.SHIELD: ("铁盾", "defense", 10),
    TileType.GOLD_SMALL: ("小金币", "gold", 50),
    TileType.GOLD_BIG: ("大金币", "gold", 100),
}

# 钥匙与门的对应关系
KEY_DOOR_MAP = {
    TileType.KEY_YELLOW: TileType.DOOR_YELLOW,
    TileType.KEY_BLUE: TileType.DOOR_BLUE,
    TileType.KEY_RED: TileType.DOOR_RED,
}

DOOR_KEY_MAP = {
    TileType.DOOR_YELLOW: "yellow",
    TileType.DOOR_BLUE: "blue",
    TileType.DOOR_RED: "red",
}

# 钥匙名称
KEY_NAMES = {
    TileType.KEY_YELLOW: "黄钥匙",
    TileType.KEY_BLUE: "蓝钥匙",
    TileType.KEY_RED: "红钥匙",
}
