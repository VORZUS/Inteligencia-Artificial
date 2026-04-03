import json
import os

class Config:
    def __init__(self):
        self.config_file = "config.json"
        self.blackbox_api_url = "https://api.blackbox.ai/api/chat"
        self.default_settings = {
            "name": "JARVIS",
            "voice_enabled": True,
            "wake_word": "jarvis",
            "voice_rate": 150,
            "voice_volume": 1.0,
            "theme": "dark",
            "api_key": "",
            "response_mode": "blackbox",
            "auto_start": False,
            "notification_sound": True,
            "language": "es",
            "mouse_speed": 1.0,
            "hotkey": "ctrl+shift+j"
        }
        self.settings = self.load_config()

    def load_config(self):
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return {**self.default_settings, **json.load(f)}
            except:
                return self.default_settings.copy()
        return self.default_settings.copy()

    def save_config(self):
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.settings, f, indent=4, ensure_ascii=False)

    def update(self, key, value):
        self.settings[key] = value
        self.save_config()

    def get(self, key, default=None):
        return self.settings.get(key, default)

config = Config()
