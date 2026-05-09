"""主菜单界面"""
import tkinter as tk
from .colors import UI_COLORS

class MainMenu:
    """主菜单类"""
    
    def __init__(self, root, callbacks):
        """
        root: Tk根窗口
        callbacks: 回调函数字典 {
            'start_game': 开始新游戏,
            'continue_game': 继续游戏,
            'settings': 设置,
            'quit': 退出
        }
        """
        self.root = root
        self.callbacks = callbacks
        self.frame = None
        self.buttons = []
        self.selected_index = 0
        self.has_save = False
        
    def show(self, has_save=False):
        """显示主菜单"""
        self.has_save = has_save
        self.selected_index = 0
        
        if self.frame:
            self.frame.destroy()
        
        self.frame = tk.Frame(self.root, bg=UI_COLORS["bg"])
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_frame = tk.Frame(self.frame, bg=UI_COLORS["bg"])
        title_frame.pack(pady=40)
        
        title = tk.Label(
            title_frame,
            text="魔  塔",
            font=("SimHei", 48, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["bg"]
        )
        title.pack()
        
        subtitle = tk.Label(
            title_frame,
            text="Magic Tower",
            font=("Arial", 16),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["bg"]
        )
        subtitle.pack(pady=10)
        
        # 菜单按钮
        menu_frame = tk.Frame(self.frame, bg=UI_COLORS["bg"])
        menu_frame.pack(pady=20)
        
        self.buttons = []
        menu_items = [
            ("开始游戏", self.callbacks.get('start_game')),
            ("继续游戏", self.callbacks.get('continue_game')),
            ("设    置", self.callbacks.get('settings')),
            ("退出游戏", self.callbacks.get('quit'))
        ]
        
        for i, (text, callback) in enumerate(menu_items):
            btn = tk.Label(
                menu_frame,
                text=text,
                font=("SimHei", 20),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["bg"],
                width=12,
                cursor="hand2"
            )
            btn.pack(pady=10)
            btn.bind("<Button-1>", lambda e, cb=callback, idx=i: self._on_click(cb, idx))
            btn.bind("<Enter>", lambda e, idx=i: self._on_hover(idx))
            self.buttons.append(btn)
        
        # 如果没有存档，禁用继续游戏
        if not has_save:
            self.buttons[1].config(fg="#666666", cursor="")
        
        self._update_selection()
        
        # 绑定键盘事件
        self.root.bind("<Up>", self._on_key_up)
        self.root.bind("<Down>", self._on_key_down)
        self.root.bind("<Return>", self._on_enter)
        self.root.bind("<space>", self._on_enter)
        
        # 版本信息
        version = tk.Label(
            self.frame,
            text="v1.0.0",
            font=("Arial", 10),
            fg="#666666",
            bg=UI_COLORS["bg"]
        )
        version.pack(side=tk.BOTTOM, pady=20)
    
    def hide(self):
        """隐藏主菜单"""
        if self.frame:
            self.root.unbind("<Up>")
            self.root.unbind("<Down>")
            self.root.unbind("<Return>")
            self.root.unbind("<space>")
            self.frame.destroy()
            self.frame = None
    
    def _update_selection(self):
        """更新选中状态"""
        for i, btn in enumerate(self.buttons):
            if i == self.selected_index:
                btn.config(
                    fg=UI_COLORS["highlight"],
                    font=("SimHei", 22, "bold")
                )
            else:
                if i == 1 and not self.has_save:
                    btn.config(fg="#666666", font=("SimHei", 20))
                else:
                    btn.config(fg=UI_COLORS["text"], font=("SimHei", 20))
    
    def _on_hover(self, index):
        """鼠标悬停"""
        if index == 1 and not self.has_save:
            return
        self.selected_index = index
        self._update_selection()
    
    def _on_click(self, callback, index):
        """点击按钮"""
        if index == 1 and not self.has_save:
            return
        if callback:
            callback()
    
    def _on_key_up(self, event):
        """上键"""
        self.selected_index = (self.selected_index - 1) % len(self.buttons)
        # 跳过禁用的按钮
        if self.selected_index == 1 and not self.has_save:
            self.selected_index = 0
        self._update_selection()
    
    def _on_key_down(self, event):
        """下键"""
        self.selected_index = (self.selected_index + 1) % len(self.buttons)
        # 跳过禁用的按钮
        if self.selected_index == 1 and not self.has_save:
            self.selected_index = 2
        self._update_selection()
    
    def _on_enter(self, event):
        """回车确认"""
        if self.selected_index == 1 and not self.has_save:
            return
        callbacks_list = [
            self.callbacks.get('start_game'),
            self.callbacks.get('continue_game'),
            self.callbacks.get('settings'),
            self.callbacks.get('quit')
        ]
        callback = callbacks_list[self.selected_index]
        if callback:
            callback()
