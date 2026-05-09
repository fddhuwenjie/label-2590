"""游戏内菜单弹窗"""
import tkinter as tk
from tkinter import messagebox
from .colors import UI_COLORS

class MenuPopup:
    """游戏内菜单弹窗"""
    
    def __init__(self, root, controller):
        self.root = root
        self.controller = controller
        self.popup = None
        self.selected_index = 0
        self.buttons = []
    
    def show(self):
        """显示菜单"""
        if self.popup:
            self.popup.destroy()
        
        self.popup = tk.Toplevel(self.root)
        self.popup.title("菜单")
        self.popup.configure(bg=UI_COLORS["bg"])
        self.popup.resizable(False, False)
        self.popup.transient(self.root)
        
        # 先隐藏窗口，设置位置后再显示
        self.popup.withdraw()
        
        # 设置大小并居中
        popup_width = 300
        popup_height = 400
        self.root.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - popup_width) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - popup_height) // 2
        self.popup.geometry(f"{popup_width}x{popup_height}+{x}+{y}")
        
        # 添加边框效果
        self.popup.config(relief="raised", borderwidth=2)
        
        # 确保窗口正确显示
        self.popup.deiconify()
        self.popup.lift()
        self.popup.grab_set()
        
        # 标题
        title = tk.Label(
            self.popup,
            text="游戏菜单",
            font=("SimHei", 20, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["bg"]
        )
        title.pack(pady=30)
        
        # 菜单项
        self.buttons = []
        menu_items = [
            ("存档", self._save_game),
            ("读档", self._load_game),
            ("怪物图鉴", self._show_monster_book),
            ("返回主菜单", self._back_to_menu),
            ("继续游戏", self._close)
        ]
        
        for i, (text, callback) in enumerate(menu_items):
            btn = tk.Label(
                self.popup,
                text=text,
                font=("SimHei", 16),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["bg"],
                width=15,
                cursor="hand2"
            )
            btn.pack(pady=10)
            btn.bind("<Button-1>", lambda e, cb=callback: cb())
            btn.bind("<Enter>", lambda e, idx=i: self._on_hover(idx))
            self.buttons.append(btn)
        
        self.selected_index = 0
        self._update_selection()
        
        # 绑定键盘
        self.popup.bind("<Up>", self._on_key_up)
        self.popup.bind("<Down>", self._on_key_down)
        self.popup.bind("<Return>", self._on_enter)
        self.popup.bind("<Escape>", lambda e: self._close())
        
        self.popup.focus_set()
    
    def _update_selection(self):
        """更新选中状态"""
        for i, btn in enumerate(self.buttons):
            if i == self.selected_index:
                btn.config(fg=UI_COLORS["highlight"], font=("SimHei", 18, "bold"))
            else:
                btn.config(fg=UI_COLORS["text"], font=("SimHei", 16))
    
    def _on_hover(self, index):
        self.selected_index = index
        self._update_selection()
    
    def _on_key_up(self, event):
        self.selected_index = (self.selected_index - 1) % len(self.buttons)
        self._update_selection()
    
    def _on_key_down(self, event):
        self.selected_index = (self.selected_index + 1) % len(self.buttons)
        self._update_selection()
    
    def _on_enter(self, event):
        callbacks = [
            self._save_game,
            self._load_game,
            self._show_monster_book,
            self._back_to_menu,
            self._close
        ]
        callbacks[self.selected_index]()
    
    def _save_game(self):
        """存档"""
        self._close()
        SaveLoadDialog(self.root, self.controller, mode="save").show()
    
    def _load_game(self):
        """读档"""
        self._close()
        SaveLoadDialog(self.root, self.controller, mode="load").show()
    
    def _show_monster_book(self):
        """显示怪物图鉴"""
        self._close()
        self.controller.show_monster_book()
    
    def _back_to_menu(self):
        """返回主菜单"""
        if self._ask_yes_no("确认", "确定要返回主菜单吗？"):
            self._close()
            self.controller.back_to_menu()
    
    def _ask_yes_no(self, title, message):
        """自定义中文确认对话框"""
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.configure(bg=UI_COLORS["bg"])
        dialog.resizable(False, False)
        dialog.transient(self.root)
        
        # 先隐藏窗口，设置位置后再显示
        dialog.withdraw()
        
        # 设置大小并居中
        dialog_width = 350
        dialog_height = 150
        self.root.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - dialog_width) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - dialog_height) // 2
        dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # 添加边框效果
        dialog.config(relief="raised", borderwidth=2)
        
        dialog.deiconify()
        dialog.lift()
        dialog.grab_set()
        
        # 消息
        msg_label = tk.Label(
            dialog,
            text=message,
            font=("SimHei", 12),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["bg"]
        )
        msg_label.pack(pady=20)
        
        # 按钮框架
        btn_frame = tk.Frame(dialog, bg=UI_COLORS["bg"])
        btn_frame.pack(pady=10)
        
        result = [False]
        
        def on_yes():
            result[0] = True
            dialog.destroy()
        
        def on_no():
            result[0] = False
            dialog.destroy()
        
        # 是按钮
        yes_btn = tk.Label(
            btn_frame,
            text="是",
            font=("SimHei", 12),
            fg="#FFFFFF",
            bg="#4CAF50",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        yes_btn.pack(side=tk.LEFT, padx=10)
        yes_btn.bind("<Button-1>", lambda e: on_yes())
        yes_btn.bind("<Enter>", lambda e: yes_btn.config(bg="#45a049"))
        yes_btn.bind("<Leave>", lambda e: yes_btn.config(bg="#4CAF50"))
        
        # 否按钮
        no_btn = tk.Label(
            btn_frame,
            text="否",
            font=("SimHei", 12),
            fg="#FFFFFF",
            bg="#f44336",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        no_btn.pack(side=tk.LEFT, padx=10)
        no_btn.bind("<Button-1>", lambda e: on_no())
        no_btn.bind("<Enter>", lambda e: no_btn.config(bg="#da190b"))
        no_btn.bind("<Leave>", lambda e: no_btn.config(bg="#f44336"))
        
        # 绑定键盘事件
        dialog.bind("<Return>", lambda e: on_yes())
        dialog.bind("<Escape>", lambda e: on_no())
        
        dialog.wait_window()
        return result[0]
    
    def _close(self):
        """关闭菜单"""
        if self.popup:
            self.popup.destroy()
            self.popup = None


class SaveLoadDialog:
    """存档/读档对话框"""
    
    def __init__(self, root, controller, mode="save"):
        self.root = root
        self.controller = controller
        self.mode = mode
        self.dialog = None
    
    def show(self):
        """显示对话框"""
        self.dialog = tk.Toplevel(self.root)
        self.dialog.title("存档" if self.mode == "save" else "读档")
        self.dialog.configure(bg=UI_COLORS["bg"])
        self.dialog.resizable(False, False)
        self.dialog.transient(self.root)
        
        # 先隐藏窗口，设置位置后再显示
        self.dialog.withdraw()
        
        # 设置大小并居中
        dialog_width = 350
        dialog_height = 500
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
            text="选择存档槽" if self.mode == "save" else "选择存档",
            font=("SimHei", 18, "bold"),
            fg=UI_COLORS["highlight"],
            bg=UI_COLORS["bg"]
        )
        title.pack(pady=20)
        
        # 存档槽列表
        saves = self.controller.get_save_list()
        save_dict = {s["slot_name"]: s for s in saves}
        
        slots_frame = tk.Frame(self.dialog, bg=UI_COLORS["bg"])
        slots_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        for i in range(1, 6):
            slot_name = f"存档{i}"
            save_info = save_dict.get(slot_name)
            
            slot_frame = tk.Frame(
                slots_frame,
                bg=UI_COLORS["panel"],
                cursor="hand2"
            )
            slot_frame.pack(fill=tk.X, pady=5)
            
            name_label = tk.Label(
                slot_frame,
                text=slot_name,
                font=("SimHei", 14),
                fg=UI_COLORS["text"],
                bg=UI_COLORS["panel"],
                anchor="w"
            )
            name_label.pack(fill=tk.X, padx=15, pady=(10, 0))
            
            if save_info:
                info_text = f"第{save_info['floor']}层 - {save_info['time'][:16]}"
            else:
                info_text = "空"
            
            info_label = tk.Label(
                slot_frame,
                text=info_text,
                font=("Arial", 10),
                fg="#888888",
                bg=UI_COLORS["panel"],
                anchor="w"
            )
            info_label.pack(fill=tk.X, padx=15, pady=(0, 10))
            
            # 绑定点击事件
            for widget in [slot_frame, name_label, info_label]:
                widget.bind("<Button-1>", lambda e, s=slot_name, has=save_info is not None: self._on_slot_click(s, has))
                widget.bind("<Enter>", lambda e, f=slot_frame: f.config(bg=UI_COLORS["button_hover"]))
                widget.bind("<Leave>", lambda e, f=slot_frame: f.config(bg=UI_COLORS["panel"]))
        
        # 关闭按钮
        close_btn = tk.Label(
            self.dialog,
            text="取  消",
            font=("SimHei", 14),
            fg="#FFFFFF",
            bg="#e94560",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        close_btn.pack(pady=20)
        close_btn.bind("<Button-1>", lambda e: self.dialog.destroy())
        close_btn.bind("<Enter>", lambda e: close_btn.config(bg="#ff6b6b"))
        close_btn.bind("<Leave>", lambda e: close_btn.config(bg="#e94560"))
        
        self.dialog.bind("<Escape>", lambda e: self.dialog.destroy())
    
    def _on_slot_click(self, slot_name, has_save):
        """点击存档槽"""
        if self.mode == "save":
            if has_save:
                if not self._ask_yes_no("确认", f"确定要覆盖{slot_name}吗？"):
                    return
            if self.controller.save_game(slot_name):
                messagebox.showinfo("成功", "存档成功！")
                self.dialog.destroy()
            else:
                messagebox.showerror("错误", "存档失败！")
        else:
            if not has_save:
                messagebox.showwarning("提示", "该存档槽为空")
                return
            if self.controller.load_game(slot_name):
                messagebox.showinfo("成功", "读档成功！")
                self.dialog.destroy()
            else:
                messagebox.showerror("错误", "读档失败！")
    
    def _ask_yes_no(self, title, message):
        """自定义中文确认对话框"""
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.configure(bg=UI_COLORS["bg"])
        dialog.resizable(False, False)
        dialog.transient(self.root)
        
        # 先隐藏窗口，设置位置后再显示
        dialog.withdraw()
        
        # 设置大小并居中
        dialog_width = 350
        dialog_height = 150
        self.root.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - dialog_width) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - dialog_height) // 2
        dialog.geometry(f"{dialog_width}x{dialog_height}+{x}+{y}")
        
        # 添加边框效果
        dialog.config(relief="raised", borderwidth=2)
        
        dialog.deiconify()
        dialog.lift()
        dialog.grab_set()
        
        # 消息
        msg_label = tk.Label(
            dialog,
            text=message,
            font=("SimHei", 12),
            fg=UI_COLORS["text"],
            bg=UI_COLORS["bg"]
        )
        msg_label.pack(pady=20)
        
        # 按钮框架
        btn_frame = tk.Frame(dialog, bg=UI_COLORS["bg"])
        btn_frame.pack(pady=10)
        
        result = [False]
        
        def on_yes():
            result[0] = True
            dialog.destroy()
        
        def on_no():
            result[0] = False
            dialog.destroy()
        
        # 是按钮
        yes_btn = tk.Label(
            btn_frame,
            text="是",
            font=("SimHei", 12),
            fg="#FFFFFF",
            bg="#4CAF50",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        yes_btn.pack(side=tk.LEFT, padx=10)
        yes_btn.bind("<Button-1>", lambda e: on_yes())
        yes_btn.bind("<Enter>", lambda e: yes_btn.config(bg="#45a049"))
        yes_btn.bind("<Leave>", lambda e: yes_btn.config(bg="#4CAF50"))
        
        # 否按钮
        no_btn = tk.Label(
            btn_frame,
            text="否",
            font=("SimHei", 12),
            fg="#FFFFFF",
            bg="#f44336",
            padx=20,
            pady=5,
            cursor="hand2"
        )
        no_btn.pack(side=tk.LEFT, padx=10)
        no_btn.bind("<Button-1>", lambda e: on_no())
        no_btn.bind("<Enter>", lambda e: no_btn.config(bg="#da190b"))
        no_btn.bind("<Leave>", lambda e: no_btn.config(bg="#f44336"))
        
        # 绑定键盘事件
        dialog.bind("<Return>", lambda e: on_yes())
        dialog.bind("<Escape>", lambda e: on_no())
        
        dialog.wait_window()
        return result[0]
