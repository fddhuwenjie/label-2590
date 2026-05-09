"""怪物图鉴"""
import tkinter as tk
from .colors import UI_COLORS, TILE_COLORS

class MonsterBook:
    """怪物图鉴界面"""
    
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.dialog = None
    
    def show(self):
        """显示怪物图鉴"""
        self.dialog = tk.Toplevel(self.root)
        self.dialog.title("怪物图鉴")
        self.dialog.configure(bg=UI_COLORS["bg"])
        self.dialog.resizable(False, False)
        self.dialog.transient(self.root)
        
        # 先隐藏窗口，设置位置后再显示
        self.dialog.withdraw()
        
        # 设置大小并居中
        dialog_width = 600
        dialog_height = 550
        self.root.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - dialog_width) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - dialog_height) // 2
        self.dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # 添加边框效果
        self.dialog.config(relief="raised", borderwidth=2)
        
        # 确保窗口正确显示
        self.dialog.deiconify()
        self.dialog.lift()
        self.dialog.grab_set()
        
        # 标题
        title = tk.Label(
            self.dialog,
            text="怪物图鉴",
            font=("SimHei", 20, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["bg"]
        )
        title.pack(pady=15)
        
        # 说明
        hint = tk.Label(
            self.dialog,
            text="显示当前属性下与各怪物战斗的预计损失",
            font=("SimHei", 10),
            fg="#888888",
            bg=UI_COLORS["bg"]
        )
        hint.pack()
        
        # 怪物列表容器
        container = tk.Frame(self.dialog, bg=UI_COLORS["bg"])
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # 表头
        header = tk.Frame(container, bg=UI_COLORS["panel"])
        header.pack(fill=tk.X, pady=(0, 5))
        
        headers = ["怪物", "生命", "攻击", "防御", "金币", "损失"]
        col_widths = [120, 90, 90, 90, 90, 160]
        
        # 使用网格布局
        header.grid_columnconfigure(0, weight=0, minsize=col_widths[0])
        for i in range(1, 6):
            header.grid_columnconfigure(i, weight=0, minsize=col_widths[i])
        
        for i, (text, width) in enumerate(zip(headers, col_widths)):
            tk.Label(
                header,
                text=text,
                font=("SimHei", 11, "bold"),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"],
                anchor="w"
            ).grid(row=0, column=i, padx=5, pady=8, sticky="w")
        
        # 获取怪物数据
        monsters = self.controller.get_monsters_preview()
        
        for monster in monsters:
            row = tk.Frame(container, bg=UI_COLORS["panel"])
            row.pack(fill=tk.X, pady=2)
            
            # 设置网格布局
            row.grid_columnconfigure(0, weight=0, minsize=col_widths[0])
            for i in range(1, 6):
                row.grid_columnconfigure(i, weight=0, minsize=col_widths[i])
            
            # 怪物颜色标识
            color = TILE_COLORS.get(monster["tile"], "#888888")
            
            # 名称（带颜色）
            name_frame = tk.Frame(row, bg=UI_COLORS["panel"])
            name_frame.grid(row=0, column=0, padx=5, pady=6, sticky="w")
            
            color_box = tk.Canvas(name_frame, width=16, height=16, bg=UI_COLORS["panel"], highlightthickness=0)
            color_box.pack(side=tk.LEFT, padx=(0, 3))
            color_box.create_rectangle(2, 2, 14, 14, fill=color, outline="#FFFFFF")
            
            tk.Label(
                name_frame,
                text=monster["name"],
                font=("SimHei", 11),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"],
                anchor="w"
            ).pack(side=tk.LEFT)
            
            # 属性
            for i, value in enumerate([monster["hp"], monster["attack"], monster["defense"], monster["gold"]], start=1):
                tk.Label(
                    row,
                    text=str(value),
                    font=("Arial", 11),
                    fg=UI_COLORS["text"],
                    bg=UI_COLORS["panel"],
                    anchor="w"
                ).grid(row=0, column=i, padx=5, pady=6, sticky="w")
            
            # 损失
            if monster["can_win"]:
                damage_text = str(monster["damage"])
                damage_color = "#00FF00" if monster["damage"] == 0 else "#FFFF00" if monster["damage"] < 100 else "#FF6B6B"
            else:
                damage_text = "无法战胜"
                damage_color = "#FF0000"
            
            tk.Label(
                row,
                text=damage_text,
                font=("SimHei", 11, "bold"),
                fg=damage_color,
                bg=UI_COLORS["panel"],
                anchor="w"
            ).grid(row=0, column=5, padx=5, pady=6, sticky="w")
        
        # 关闭按钮
        close_btn = tk.Label(
            self.dialog,
            text="关  闭",
            font=("SimHei", 14),
            fg="#FFFFFF",
            bg="#e94560",
            padx=30,
            pady=8,
            cursor="hand2"
        )
        close_btn.pack(pady=15)
        close_btn.bind("<Button-1>", lambda e: self.dialog.destroy())
        close_btn.bind("<Enter>", lambda e: close_btn.config(bg="#ff6b6b"))
        close_btn.bind("<Leave>", lambda e: close_btn.config(bg="#e94560"))
        
        self.dialog.bind("<Escape>", lambda e: self.dialog.destroy())
