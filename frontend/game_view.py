"""游戏主界面"""
import tkinter as tk
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from .colors import UI_COLORS, TILE_COLORS, PLAYER_COLOR
from Backend.constants import TileType, MONSTER_DATA
from Backend.map_data import MAP_WIDTH, MAP_HEIGHT
from Backend.config import config

CELL_SIZE = 40

class GameView:
    """游戏主界面类"""
    
    def __init__(self, root, game_controller):
        self.root = root
        self.controller = game_controller
        self.frame = None
        self.canvas = None
        self.info_labels = {}
        self.message_label = None
        
    def show(self):
        """显示游戏界面"""
        if self.frame:
            self.frame.destroy()
        
        self.frame = tk.Frame(self.root, bg=UI_COLORS["bg"])
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # 顶部信息栏
        self._create_top_bar()
        
        # 主游戏区域
        main_frame = tk.Frame(self.frame, bg=UI_COLORS["bg"])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 左侧属性面板
        self._create_status_panel(main_frame)
        
        # 中间地图区域
        self._create_map_canvas(main_frame)
        
        # 右侧钥匙面板
        self._create_key_panel(main_frame)
        
        # 底部消息栏
        self._create_message_bar()
        
        # 获取键位配置
        keys = config.get_keys()
        
        # 方向键（始终可用）
        self.root.bind("<Up>", lambda e: self.controller.move(0, -1))
        self.root.bind("<Down>", lambda e: self.controller.move(0, 1))
        self.root.bind("<Left>", lambda e: self.controller.move(-1, 0))
        self.root.bind("<Right>", lambda e: self.controller.move(1, 0))
        
        # 使用配置的键位
        def bind_key(key, action):
            """绑定键位，支持方向键和普通键"""
            if key in ['up', 'down', 'left', 'right']:
                # 方向键已经绑定，跳过
                pass
            else:
                # 普通字母键
                self.root.bind(f"<Key-{key}>", lambda e: action())
                self.root.bind(f"<Key-{key.upper()}>", lambda e: action())
        
        bind_key(keys['move_up'], lambda: self.controller.move(0, -1))
        bind_key(keys['move_down'], lambda: self.controller.move(0, 1))
        bind_key(keys['move_left'], lambda: self.controller.move(-1, 0))
        bind_key(keys['move_right'], lambda: self.controller.move(1, 0))
        
        # 菜单键
        menu_key = keys['open_menu']
        if menu_key not in ['up', 'down', 'left', 'right']:
            self.root.bind(f"<Key-{menu_key}>", lambda e: self.controller.show_menu())
            self.root.bind(f"<Key-{menu_key.upper()}>", lambda e: self.controller.show_menu())
        self.root.bind("<Escape>", lambda e: self.controller.show_menu())
        
        self.update()
    
    def hide(self):
        """隐藏游戏界面"""
        if self.frame:
            # 解绑方向键
            self.root.unbind("<Up>")
            self.root.unbind("<Down>")
            self.root.unbind("<Left>")
            self.root.unbind("<Right>")
            
            # 解绑配置的键位
            keys = config.get_keys()
            
            def unbind_key(key):
                """解绑键位，支持方向键和普通键"""
                if key not in ['up', 'down', 'left', 'right']:
                    self.root.unbind(f"<Key-{key}>")
                    self.root.unbind(f"<Key-{key.upper()}>")
            
            unbind_key(keys['move_up'])
            unbind_key(keys['move_down'])
            unbind_key(keys['move_left'])
            unbind_key(keys['move_right'])
            unbind_key(keys['open_menu'])
            
            # 解绑ESC键
            self.root.unbind("<Escape>")
            
            self.frame.destroy()
            self.frame = None
    
    def _create_top_bar(self):
        """创建顶部栏"""
        top_frame = tk.Frame(self.frame, bg=UI_COLORS["panel"], height=50)
        top_frame.pack(fill=tk.X, padx=10, pady=(10, 0))
        top_frame.pack_propagate(False)
        
        # 楼层显示
        self.floor_label = tk.Label(
            top_frame,
            text="第 1 层",
            font=("SimHei", 16, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["panel"]
        )
        self.floor_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        # 菜单按钮
        menu_btn = tk.Label(
            top_frame,
            text="☰ 菜单",
            font=("SimHei", 14),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["button"],
            padx=15,
            pady=5,
            cursor="hand2"
        )
        menu_btn.pack(side=tk.RIGHT, padx=20, pady=8)
        menu_btn.bind("<Button-1>", lambda e: self.controller.show_menu())
        menu_btn.bind("<Enter>", lambda e: menu_btn.config(bg=UI_COLORS["button_hover"]))
        menu_btn.bind("<Leave>", lambda e: menu_btn.config(bg=UI_COLORS["button"]))
    
    def _create_status_panel(self, parent):
        """创建状态面板"""
        panel = tk.Frame(parent, bg=UI_COLORS["panel"], width=120)
        panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        panel.pack_propagate(False)
        
        title = tk.Label(
            panel,
            text="勇者属性",
            font=("SimHei", 14, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["panel"]
        )
        title.pack(pady=15)
        
        stats = [
            ("hp", "生命", "#FF6B6B"),
            ("attack", "攻击", "#FFD700"),
            ("defense", "防御", "#4169E1"),
            ("gold", "金币", "#FFA500"),
        ]
        
        for key, label, color in stats:
            frame = tk.Frame(panel, bg=UI_COLORS["panel"])
            frame.pack(fill=tk.X, padx=10, pady=8)
            
            name_label = tk.Label(
                frame,
                text=label,
                font=("SimHei", 11),
                fg=color,
                bg=UI_COLORS["panel"],
                anchor="w"
            )
            name_label.pack(fill=tk.X)
            
            value_label = tk.Label(
                frame,
                text="0",
                font=("Arial", 14, "bold"),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"],
                anchor="w"
            )
            value_label.pack(fill=tk.X)
            
            self.info_labels[key] = value_label
    
    def _create_map_canvas(self, parent):
        """创建地图画布"""
        canvas_width = MAP_WIDTH * CELL_SIZE
        canvas_height = MAP_HEIGHT * CELL_SIZE
        
        canvas_frame = tk.Frame(
            parent,
            bg=UI_COLORS["border"],
            padx=2,
            pady=2
        )
        canvas_frame.pack(side=tk.LEFT)
        
        self.canvas = tk.Canvas(
            canvas_frame,
            width=canvas_width,
            height=canvas_height,
            bg="#2a2a2a",
            highlightthickness=0
        )
        self.canvas.pack()
    
    def _create_key_panel(self, parent):
        """创建钥匙面板"""
        panel = tk.Frame(parent, bg=UI_COLORS["panel"], width=120)
        panel.pack(side=tk.LEFT, fill=tk.Y, padx=(10, 0))
        panel.pack_propagate(False)
        
        title = tk.Label(
            panel,
            text="钥匙",
            font=("SimHei", 14, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["panel"]
        )
        title.pack(pady=15)
        
        keys = [
            ("yellow", "黄钥匙", "#FFD700"),
            ("blue", "蓝钥匙", "#4169E1"),
            ("red", "红钥匙", "#DC143C"),
        ]
        
        for key, label, color in keys:
            frame = tk.Frame(panel, bg=UI_COLORS["panel"])
            frame.pack(fill=tk.X, padx=10, pady=8)
            
            name_label = tk.Label(
                frame,
                text=label,
                font=("SimHei", 11),
                fg=color,
                bg=UI_COLORS["panel"],
                anchor="w"
            )
            name_label.pack(fill=tk.X)
            
            value_label = tk.Label(
                frame,
                text="0",
                font=("Arial", 14, "bold"),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"],
                anchor="w"
            )
            value_label.pack(fill=tk.X)
            
            self.info_labels[f"key_{key}"] = value_label
    
    def _create_message_bar(self):
        """创建消息栏"""
        msg_frame = tk.Frame(self.frame, bg=UI_COLORS["panel"], height=40)
        msg_frame.pack(fill=tk.X, padx=10, pady=10)
        msg_frame.pack_propagate(False)
        
        self.message_label = tk.Label(
            msg_frame,
            text="方向键/WASD移动 | M/Esc菜单",
            font=("SimHei", 12),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["panel"]
        )
        self.message_label.pack(pady=8)
    
    def update(self):
        """更新界面"""
        state = self.controller.get_state()
        if not state:
            return
        
        # 更新楼层
        self.floor_label.config(text=f"第 {state.current_floor + 1} 层")
        
        # 更新属性
        player = state.player
        self.info_labels["hp"].config(text=str(player.hp))
        self.info_labels["attack"].config(text=str(player.attack))
        self.info_labels["defense"].config(text=str(player.defense))
        self.info_labels["gold"].config(text=str(player.gold))
        
        # 更新钥匙
        self.info_labels["key_yellow"].config(text=str(player.keys["yellow"]))
        self.info_labels["key_blue"].config(text=str(player.keys["blue"]))
        self.info_labels["key_red"].config(text=str(player.keys["red"]))
        
        # 更新消息
        if state.message:
            self.message_label.config(text=state.message)
        
        # 重绘地图
        self._draw_map(state)
    
    def _draw_map(self, state):
        """绘制地图"""
        self.canvas.delete("all")
        
        current_map = state.get_current_map()
        
        for y, row in enumerate(current_map):
            for x, tile in enumerate(row):
                x1 = x * CELL_SIZE
                y1 = y * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                
                # 绘制地板
                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=TILE_COLORS.get(TileType.EMPTY, "#3a3a3a"),
                    outline="#2a2a2a"
                )
                
                # 绘制地图元素
                if tile != TileType.EMPTY:
                    self._draw_tile(x1, y1, x2, y2, tile)
        
        # 绘制玩家
        px = state.player.x * CELL_SIZE
        py = state.player.y * CELL_SIZE
        self.canvas.create_oval(
            px + 5, py + 5,
            px + CELL_SIZE - 5, py + CELL_SIZE - 5,
            fill=PLAYER_COLOR,
            outline="#FFFFFF",
            width=2
        )
    
    def _draw_tile(self, x1, y1, x2, y2, tile):
        """绘制单个地图块"""
        color = TILE_COLORS.get(tile, "#888888")
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        
        if tile == TileType.WALL:
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#3a3a3a")
        
        elif tile in [TileType.STAIR_UP, TileType.STAIR_DOWN]:
            # 楼梯用三角形表示
            if tile == TileType.STAIR_UP:
                self.canvas.create_polygon(
                    cx, y1 + 8, x1 + 8, y2 - 8, x2 - 8, y2 - 8,
                    fill=color, outline="#FFFFFF"
                )
            else:
                self.canvas.create_polygon(
                    x1 + 8, y1 + 8, x2 - 8, y1 + 8, cx, y2 - 8,
                    fill=color, outline="#FFFFFF"
                )
        
        elif tile in [TileType.DOOR_YELLOW, TileType.DOOR_BLUE, TileType.DOOR_RED]:
            # 门用矩形表示
            self.canvas.create_rectangle(
                x1 + 5, y1 + 2, x2 - 5, y2 - 2,
                fill=color, outline="#FFFFFF", width=2
            )
        
        elif tile in [TileType.KEY_YELLOW, TileType.KEY_BLUE, TileType.KEY_RED]:
            # 钥匙用小圆形表示
            self.canvas.create_oval(
                cx - 8, cy - 8, cx + 8, cy + 8,
                fill=color, outline="#FFFFFF"
            )
        
        elif tile in [TileType.POTION_RED, TileType.POTION_BLUE]:
            # 药水
            self.canvas.create_oval(
                cx - 10, cy - 10, cx + 10, cy + 10,
                fill=color, outline="#FFFFFF"
            )
        
        elif tile in [TileType.GEM_RED, TileType.GEM_BLUE]:
            # 宝石用菱形
            self.canvas.create_polygon(
                cx, y1 + 5, x2 - 5, cy, cx, y2 - 5, x1 + 5, cy,
                fill=color, outline="#FFFFFF"
            )
        
        elif tile in [TileType.SWORD, TileType.SHIELD]:
            # 武器装备
            self.canvas.create_rectangle(
                x1 + 8, y1 + 8, x2 - 8, y2 - 8,
                fill=color, outline="#FFFFFF", width=2
            )
        
        elif tile in [TileType.GOLD_SMALL, TileType.GOLD_BIG]:
            # 金币
            self.canvas.create_oval(
                cx - 10, cy - 10, cx + 10, cy + 10,
                fill=color, outline="#FFFFFF"
            )
            self.canvas.create_text(cx, cy, text="$", font=("Arial", 12, "bold"))
        
        elif tile in MONSTER_DATA:
            # 怪物用方形+颜色区分
            self.canvas.create_rectangle(
                x1 + 4, y1 + 4, x2 - 4, y2 - 4,
                fill=color, outline="#FFFFFF", width=2
            )
            # 怪物眼睛
            self.canvas.create_oval(cx - 8, cy - 5, cx - 3, cy, fill="#000000")
            self.canvas.create_oval(cx + 3, cy - 5, cx + 8, cy, fill="#000000")
