#!/usr/bin/env python3
"""魔塔游戏主程序入口"""
import tkinter as tk
import sys
import os

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Backend import GameState, GameLogic, Database
from Frontend import MainMenu, GameView, MenuPopup, MonsterBook, SettingsView
from Frontend.colors import UI_COLORS

class GameController:
    """游戏控制器 - 前后端交互接口"""
    
    def __init__(self, root):
        self.root = root
        self.db = Database()
        self.state = None
        self.logic = None
        
        # 界面组件
        self.main_menu = None
        self.game_view = None
        self.menu_popup = None
        self.monster_book = None
        
        self._setup_window()
        self._show_main_menu()
    
    def _setup_window(self):
        """设置窗口"""
        self.root.title("魔塔")
        self.root.geometry("700x600")
        self.root.configure(bg=UI_COLORS["bg"])
        self.root.resizable(False, False)
        
        # 居中显示
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def _show_main_menu(self):
        """显示主菜单"""
        if self.game_view:
            self.game_view.hide()
        
        callbacks = {
            'start_game': self.start_new_game,
            'continue_game': self.continue_game,
            'settings': self.show_settings,
            'quit': self.quit_game
        }
        
        self.main_menu = MainMenu(self.root, callbacks)
        self.main_menu.show(has_save=self.db.has_saves())
    
    def start_new_game(self):
        """开始新游戏"""
        self.state = GameState()
        self.logic = GameLogic(self.state)
        self._start_game()
    
    def continue_game(self):
        """继续游戏（加载最近存档）"""
        saves = self.db.get_save_list()
        if saves:
            data = self.db.load_game(saves[0]["slot_name"])
            if data:
                self.state = GameState()
                self.state.from_dict(data)
                self.logic = GameLogic(self.state)
                self._start_game()
    
    def _start_game(self):
        """启动游戏界面"""
        if self.main_menu:
            self.main_menu.hide()
        
        self.game_view = GameView(self.root, self)
        self.game_view.show()
    
    def show_settings(self):
        """显示设置"""
        # 暂时解绑主菜单键盘事件，避免冲突
        self.root.unbind("<Up>")
        self.root.unbind("<Down>")
        self.root.unbind("<Return>")
        self.root.unbind("<space>")
        
        def on_settings_close():
            # 恢复主菜单键盘绑定
            if self.main_menu and self.main_menu.frame:
                self.main_menu._update_selection()
                self.root.bind("<Up>", self.main_menu._on_key_up)
                self.root.bind("<Down>", self.main_menu._on_key_down)
                self.root.bind("<Return>", self.main_menu._on_enter)
                self.root.bind("<space>", self.main_menu._on_enter)
        
        SettingsView(self.root, on_settings_close).show()
    
    def quit_game(self):
        """退出游戏"""
        self.root.quit()
    
    # === 游戏操作接口 ===
    
    def move(self, dx, dy):
        """移动玩家"""
        if self.logic and not self.state.game_over:
            self.logic.move_player(dx, dy)
            self.game_view.update()
            
            # 检查游戏结束
            if self.state.game_over or self.state.game_won:
                self._show_game_over()
    
    def _show_game_over(self):
        """显示游戏结束"""
        if self.state.game_won:
            msg = "恭喜通关！\n你成功击败了魔王！"
        else:
            msg = "游戏结束\n你被击败了..."
        
        from tkinter import messagebox
        messagebox.showinfo("游戏结束", msg)
    
    def get_state(self):
        """获取游戏状态"""
        return self.state
    
    def show_menu(self):
        """显示游戏内菜单"""
        self.menu_popup = MenuPopup(self.root, self)
        self.menu_popup.show()
    
    def show_monster_book(self):
        """显示怪物图鉴"""
        self.monster_book = MonsterBook(self.root, self)
        self.monster_book.show()
    
    def get_monsters_preview(self):
        """获取怪物战斗预览"""
        if self.logic:
            return self.logic.get_all_monsters_preview()
        return []
    
    def save_game(self, slot_name):
        """存档"""
        if self.state:
            return self.db.save_game(slot_name, self.state)
        return False
    
    def load_game(self, slot_name):
        """读档"""
        data = self.db.load_game(slot_name)
        if data:
            self.state.from_dict(data)
            self.logic = GameLogic(self.state)
            self.game_view.update()
            return True
        return False
    
    def get_save_list(self):
        """获取存档列表"""
        return self.db.get_save_list()
    
    def back_to_menu(self):
        """返回主菜单"""
        self._show_main_menu()


def main():
    """主函数"""
    root = tk.Tk()
    app = GameController(root)
    root.mainloop()


if __name__ == "__main__":
    main()
