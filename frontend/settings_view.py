"""设置界面"""
import tkinter as tk
from .colors import UI_COLORS
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from Backend.config import config

class SettingsView:
    """设置界面"""
    
    def __init__(self, root, on_close):
        self.root = root
        self.on_close = on_close
        self.dialog = None
        self.selected_index = 0
        self.buttons = []
        self.key_buttons = {}
        self.controls_labels = []
        self.key_display_names = {
            'up': '↑',
            'down': '↓',
            'left': '←',
            'right': '→',
        }
    
    def show(self):
        """显示设置界面"""
        self.dialog = tk.Toplevel(self.root)
        self.dialog.title("设置")
        self.dialog.configure(bg=UI_COLORS["bg"])
        self.dialog.resizable(False, False)
        self.dialog.transient(self.root)
        self.dialog.attributes("-alpha", 0.95)
        
        # 先隐藏窗口，设置位置后再显示
        self.dialog.withdraw()
        
        # 先设置大小
        dialog_width = 500
        dialog_height = 580
        
        # 居中显示（相对于屏幕）
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        self.dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # 添加边框效果
        self.dialog.config(relief="raised", borderwidth=2)
        
        # 确保窗口显示后再grab
        self.dialog.deiconify()
        self.dialog.lift()
        self.dialog.focus_force()
        self.dialog.grab_set()
        
        # 标题
        title = tk.Label(
            self.dialog,
            text="游戏设置",
            font=("SimHei", 22, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["bg"]
        )
        title.pack(pady=30)
        
        # 设置项
        settings_frame = tk.Frame(self.dialog, bg=UI_COLORS["bg"])
        settings_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=10)
        
        # 键位设置
        keys_frame = tk.Frame(settings_frame, bg=UI_COLORS["panel"], relief="groove", borderwidth=1)
        keys_frame.pack(fill=tk.X, pady=10, ipady=10)
        
        tk.Label(
            keys_frame,
            text="键位设置",
            font=("SimHei", 14, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["panel"]
        ).pack(pady=(10, 10))
        
        keys = config.get_keys()
        key_mappings = [
            ("move_up", "向上移动"),
            ("move_down", "向下移动"),
            ("move_left", "向左移动"),
            ("move_right", "向右移动"),
            ("open_menu", "打开菜单"),
        ]
        
        # 使用grid布局确保对齐
        keys_grid = tk.Frame(keys_frame, bg=UI_COLORS["panel"])
        keys_grid.pack(padx=20, pady=5)
        
        for i, (action, label) in enumerate(key_mappings):
            # 标签
            tk.Label(
                keys_grid,
                text=label,
                font=("SimHei", 11),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"],
                width=10,
                anchor="e"
            ).grid(row=i, column=0, padx=(0, 10), pady=5, sticky="e")
            
            # 获取显示名称
            key_value = keys[action]
            display_text = self.key_display_names.get(key_value, key_value.upper())
            
            # 键位按钮
            key_btn = tk.Label(
                keys_grid,
                text=display_text,
                font=("Arial", 11, "bold"),
                fg=UI_COLORS["highlight"],
                bg=UI_COLORS["button"],
                width=5,
                cursor="hand2",
                relief="raised",
                borderwidth=1
            )
            key_btn.grid(row=i, column=1, padx=(10, 0), pady=5)
            key_btn.bind("<Button-1>", lambda e, act=action, btn=key_btn: self._change_key(act, btn))
            self.key_buttons[action] = key_btn
        
        # 重置键位按钮
        reset_btn = tk.Label(
            keys_frame,
            text="重置为默认键位",
            font=("SimHei", 11),
            fg="#ff6b6b",
            bg=UI_COLORS["panel"],
            cursor="hand2"
        )
        reset_btn.pack(pady=(10, 0))
        reset_btn.bind("<Button-1>", lambda e: self._reset_keys())
        
        # 操作说明
        info_frame = tk.Frame(settings_frame, bg=UI_COLORS["panel"], relief="groove", borderwidth=1)
        info_frame.pack(fill=tk.X, pady=10, ipady=10)
        
        tk.Label(
            info_frame,
            text="操作说明",
            font=("SimHei", 14, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["panel"]
        ).pack(pady=(10, 10))
        
        # 保存操作说明标签的引用
        self.controls_labels = []
        self._update_controls_labels(info_frame)
        
        tk.Label(info_frame, text="", bg=UI_COLORS["panel"]).pack(pady=5)
        
        # 游戏信息
        info_frame2 = tk.Frame(settings_frame, bg=UI_COLORS["panel"], relief="groove", borderwidth=1)
        info_frame2.pack(fill=tk.X, pady=10, ipady=10)
        
        tk.Label(
            info_frame2,
            text="游戏信息",
            font=("SimHei", 14, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["panel"]
        ).pack(pady=(10, 10))
        
        tk.Label(
            info_frame2,
            text="魔塔 v1.0.0",
            font=("SimHei", 11),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["panel"]
        ).pack(pady=3)
        
        tk.Label(
            info_frame2,
            text="经典固定数值策略RPG",
            font=("SimHei", 11),
            fg="#a4b0be",
            bg=UI_COLORS["panel"]
        ).pack(pady=(3, 10))
        
        # 按钮区域
        btn_frame = tk.Frame(self.dialog, bg=UI_COLORS["bg"])
        btn_frame.pack(pady=20)
        
        self.buttons = []
        
        # 关闭按钮
        close_btn = tk.Label(
            btn_frame,
            text="返  回",
            font=("SimHei", 14),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["button"],
            padx=35,
            pady=10,
            cursor="hand2",
            relief="raised",
            borderwidth=2
        )
        close_btn.pack()
        close_btn.bind("<Button-1>", lambda e: self._close())
        close_btn.bind("<Enter>", lambda e: self._on_hover(0))
        self.buttons.append(close_btn)
        
        self.selected_index = 0
        self._update_selection()
        
        # 绑定键盘事件
        self.dialog.bind("<Escape>", lambda e: self._close())
        self.dialog.bind("<Return>", lambda e: self._close())
        self.dialog.bind("<space>", lambda e: self._close())
        self.dialog.focus_set()
    
    def _format_key(self, key):
        """格式化键位显示"""
        return self.key_display_names.get(key, key.upper())
    
    def _update_controls_labels(self, parent_frame):
        """更新操作说明标签"""
        # 清除旧标签
        for label in self.controls_labels:
            label.destroy()
        self.controls_labels = []
        
        current_keys = config.get_keys()
        move_keys = f"{self._format_key(current_keys['move_up'])}{self._format_key(current_keys['move_down'])}{self._format_key(current_keys['move_left'])}{self._format_key(current_keys['move_right'])}"
        menu_key = self._format_key(current_keys['open_menu'])
        
        controls = [
            f"方向键 / {move_keys} - 移动",
            f"{menu_key} / Esc - 打开菜单",
            "Enter / 空格 - 确认",
            "Esc - 返回/取消",
        ]
        
        for text in controls:
            label = tk.Label(
                parent_frame,
                text=text,
                font=("SimHei", 11),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"]
            )
            label.pack(pady=3)
            self.controls_labels.append(label)
    
    def _update_key_buttons(self):
        """更新键位按钮显示"""
        keys = config.get_keys()
        for action, button in self.key_buttons.items():
            key_value = keys[action]
            display_text = self.key_display_names.get(key_value, key_value.upper())
            button.config(text=display_text)
    
    def _update_selection(self):
        """更新选中状态"""
        for i, btn in enumerate(self.buttons):
            if i == self.selected_index:
                btn.config(bg=UI_COLORS["button_hover"], font=("SimHei", 14, "bold"))
            else:
                btn.config(bg=UI_COLORS["button"], font=("SimHei", 14))
    
    def _on_hover(self, index):
        """鼠标悬停"""
        self.selected_index = index
        self._update_selection()
    
    def _change_key(self, action, button):
        """修改键位"""
        # 创建键位输入对话框
        key_dialog = tk.Toplevel(self.dialog)
        key_dialog.title("修改键位")
        key_dialog.configure(bg=UI_COLORS["bg"])
        key_dialog.resizable(False, False)
        key_dialog.transient(self.dialog)
        
        # 先隐藏窗口，设置位置后再显示
        key_dialog.withdraw()
        
        # 设置大小并居中（相对于屏幕）
        dialog_width = 300
        dialog_height = 180
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - dialog_width) // 2
        y = (screen_height - dialog_height) // 2
        key_dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # 提示信息
        action_names = {
            'move_up': '向上移动',
            'move_down': '向下移动',
            'move_left': '向左移动',
            'move_right': '向右移动',
            'open_menu': '打开菜单'
        }
        
        tk.Label(
            key_dialog,
            text=f"请按下新的键位\n(修改: {action_names[action]})",
            font=("SimHei", 12),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["bg"]
        ).pack(pady=20)
        
        # 显示当前键位
        current_key = config.get_keys()[action]
        display_key = self._format_key(current_key)
        tk.Label(
            key_dialog,
            text=f"当前键位: {display_key}",
            font=("SimHei", 10),
            fg="#888888",
            bg=UI_COLORS["bg"]
        ).pack(pady=5)
        
        # 存储新键位
        new_key = [None]
        
        # 处理键盘输入
        def on_key_press(event):
            key = event.keysym.lower()
            
            # 支持字母键和方向键
            valid_keys = {
                # 字母键
                'a': 'a', 'b': 'b', 'c': 'c', 'd': 'd', 'e': 'e', 'f': 'f',
                'g': 'g', 'h': 'h', 'i': 'i', 'j': 'j', 'k': 'k', 'l': 'l',
                'm': 'm', 'n': 'n', 'o': 'o', 'p': 'p', 'q': 'q', 'r': 'r',
                's': 's', 't': 't', 'u': 'u', 'v': 'v', 'w': 'w', 'x': 'x',
                'y': 'y', 'z': 'z',
                # 方向键
                'up': 'up', 'down': 'down', 'left': 'left', 'right': 'right',
                # 数字键
                '0': '0', '1': '1', '2': '2', '3': '3', '4': '4',
                '5': '5', '6': '6', '7': '7', '8': '8', '9': '9',
            }
            
            if key in valid_keys:
                new_key[0] = valid_keys[key]
                
                # 检查是否与其他键位冲突
                keys = config.get_keys()
                if new_key[0] in keys.values() and new_key[0] != keys[action]:
                    # 键位冲突提示
                    conflict_dialog = tk.Toplevel(key_dialog)
                    conflict_dialog.title("提示")
                    conflict_dialog.configure(bg=UI_COLORS["bg"])
                    conflict_dialog.resizable(False, False)
                    conflict_dialog.transient(key_dialog)
                    
                    # 先隐藏窗口，设置位置后再显示
                    conflict_dialog.withdraw()
                    
                    # 居中显示
                    cw = 300
                    ch = 120
                    cx = (screen_width - cw) // 2
                    cy = (screen_height - ch) // 2
                    conflict_dialog.geometry(f"{cw}x{ch}+{cx}+{cy}")
                    
                    tk.Label(
                        conflict_dialog,
                        text="该键位已被使用，请选择其他键位。",
                        font=("SimHei", 11),
                        fg=UI_COLORS["text"],
                        bg=UI_COLORS["bg"]
                    ).pack(pady=20)
                    
                    ok_btn = tk.Label(
                        conflict_dialog,
                        text="确定",
                        font=("SimHei", 11),
                        fg="#FFFFFF",
                        bg="#4CAF50",
                        padx=20,
                        pady=5,
                        cursor="hand2"
                    )
                    ok_btn.pack(pady=10)
                    ok_btn.bind("<Button-1>", lambda e: conflict_dialog.destroy())
                    
                    conflict_dialog.grab_set()
                    conflict_dialog.focus_force()
                    conflict_dialog.wait_window()
                else:
                    # 设置新键位
                    config.set_key(action, key)
                    # 关闭对话框
                    key_dialog.destroy()
                    # 更新界面显示（不重新创建）
                    self._update_key_buttons()
                    # 找到操作说明的父框架并更新
                    for widget in self.dialog.winfo_children():
                        if isinstance(widget, tk.Frame):
                            for child in widget.winfo_children():
                                if isinstance(child, tk.Frame):
                                    for subchild in child.winfo_children():
                                        if isinstance(subchild, tk.Label) and subchild.cget("text") == "操作说明":
                                            self._update_controls_labels(child)
                                            break
                                    break
                            break
        
        # 绑定键盘事件 - 绑定到整个窗口
        key_dialog.bind("<Key>", on_key_press)
        key_dialog.bind("<KeyPress>", on_key_press)
        
        # 确保窗口获得焦点
        key_dialog.deiconify()
        key_dialog.lift()
        key_dialog.focus_force()
        key_dialog.grab_set()
        
        # 取消按钮
        cancel_btn = tk.Label(
            key_dialog,
            text="取消",
            font=("SimHei", 11),
            fg="#FFFFFF",
            bg="#f44336",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        cancel_btn.pack(pady=10)
        cancel_btn.bind("<Button-1>", lambda e: key_dialog.destroy())
    
    def _reset_keys(self):
        """重置键位为默认值"""
        # 确认对话框
        confirm_dialog = tk.Toplevel(self.dialog)
        confirm_dialog.title("确认")
        confirm_dialog.configure(bg=UI_COLORS["bg"])
        confirm_dialog.resizable(False, False)
        confirm_dialog.transient(self.dialog)
        
        # 先隐藏窗口，设置位置后再显示
        confirm_dialog.withdraw()
        
        # 设置大小并居中
        dialog_width = 300
        dialog_height = 150
        x = self.dialog.winfo_x() + (self.dialog.winfo_width() - dialog_width) // 2
        y = self.dialog.winfo_y() + (self.dialog.winfo_height() - dialog_height) // 2
        confirm_dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        confirm_dialog.grab_set()
        
        tk.Label(
            confirm_dialog,
            text="确定要重置为默认键位吗？",
            font=("SimHei", 12),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["bg"]
        ).pack(pady=30)
        
        # 按钮框架
        btn_frame = tk.Frame(confirm_dialog, bg=UI_COLORS["bg"])
        btn_frame.pack(pady=10)
        
        # 确定按钮
        ok_btn = tk.Label(
            btn_frame,
            text="确定",
            font=("SimHei", 11),
            fg="#FFFFFF",
            bg="#4CAF50",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        ok_btn.pack(side=tk.LEFT, padx=10)
        
        def on_ok():
            config.reset_keys()
            # 更新按钮显示
            self._update_key_buttons()
            # 更新操作说明
            for widget in self.dialog.winfo_children():
                if isinstance(widget, tk.Frame):
                    for child in widget.winfo_children():
                        if isinstance(child, tk.Frame):
                            for subchild in child.winfo_children():
                                if isinstance(subchild, tk.Label) and subchild.cget("text") == "操作说明":
                                    self._update_controls_labels(child)
                                    break
                            break
                    break
            confirm_dialog.destroy()
        
        ok_btn.bind("<Button-1>", lambda e: on_ok())
        
        # 取消按钮
        cancel_btn = tk.Label(
            btn_frame,
            text="取消",
            font=("SimHei", 11),
            fg="#FFFFFF",
            bg="#f44336",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        cancel_btn.pack(side=tk.LEFT, padx=10)
        cancel_btn.bind("<Button-1>", lambda e: confirm_dialog.destroy())
    
    def _close(self):
        """关闭设置"""
        if self.dialog:
            self.dialog.destroy()
            self.dialog = None
        if self.on_close:
            self.on_close()
