"""游戏配置管理"""
import json
import os

# 配置文件路径
CONFIG_FILE = os.path.join(os.path.dirname(__file__), 'saves', 'config.json')

# 默认键位配置
DEFAULT_KEYS = {
    'move_up': 'w',
    'move_down': 's',
    'move_left': 'a',
    'move_right': 'd',
    'open_menu': 'm',
}

class Config:
    """配置管理类"""
    
    def __init__(self):
        self.config = {}
        self.load()
    
    def load(self):
        """加载配置"""
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    self.config = json.load(f)
            else:
                self.config = {'keys': DEFAULT_KEYS}
                self.save()
        except Exception:
            self.config = {'keys': DEFAULT_KEYS}
            self.save()
    
    def save(self):
        """保存配置"""
        try:
            os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception:
            pass
    
    def get_keys(self):
        """获取键位配置"""
        return self.config.get('keys', DEFAULT_KEYS)
    
    def set_key(self, action, key):
        """设置键位"""
        if 'keys' not in self.config:
            self.config['keys'] = DEFAULT_KEYS
        self.config['keys'][action] = key
        self.save()
    
    def reset_keys(self):
        """重置键位为默认值"""
        self.config['keys'] = DEFAULT_KEYS
        self.save()

# 全局配置实例
config = Config()
