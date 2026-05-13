#!/usr/bin/env python3
"""
Configuration management for NoteMind
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional


class Config:
    """Configuration manager for NoteMind"""
    
    DEFAULT_CONFIG = {
        "notes_dir": "~/notemind/notes",
        "db_path": "~/.notemind/notemind.db",
        "editor": None,  # Auto-detect
        "ai": {
            "enabled": False,
            "embedding_model": "local",  # "local" or "openai"
            "openai_api_key": None,
            "summary_enabled": True,
            "auto_tag_enabled": True,
            "similarity_threshold": 0.75,
        },
        "ui": {
            "theme": "dark",
            "show_line_numbers": True,
            "wrap_text": True,
            "preview_lines": 10,
        },
        "search": {
            "default_limit": 20,
            "fuzzy_threshold": 0.6,
            "semantic_weight": 0.7,
            "keyword_weight": 0.3,
        },
        "templates": {
            "default": "standard",
            "custom": {}
        }
    }
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or self._get_default_config_path()
        self._config = self._load_config()
    
    def _get_default_config_path(self) -> str:
        """Get default configuration file path"""
        if os.name == "nt":  # Windows
            return os.path.expandvars(r"%APPDATA%\notemind\config.yaml")
        else:  # Unix-like
            return os.path.expanduser("~/.config/notemind/config.yaml")
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    user_config = yaml.safe_load(f) or {}
                # Merge with defaults
                return self._merge_config(self.DEFAULT_CONFIG.copy(), user_config)
            except Exception as e:
                print(f"Warning: Failed to load config: {e}. Using defaults.")
                return self.DEFAULT_CONFIG.copy()
        return self.DEFAULT_CONFIG.copy()
    
    def _merge_config(self, default: Dict, user: Dict) -> Dict:
        """Recursively merge user config with defaults"""
        for key, value in user.items():
            if key in default and isinstance(default[key], dict) and isinstance(value, dict):
                default[key] = self._merge_config(default[key], value)
            else:
                default[key] = value
        return default
    
    def save(self) -> None:
        """Save current configuration to file"""
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, "w", encoding="utf-8") as f:
            yaml.dump(self._config, f, default_flow_style=False, allow_unicode=True)
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key (supports dot notation)"""
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value by key (supports dot notation)"""
        keys = key.split(".")
        config = self._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
    
    @property
    def notes_dir(self) -> Path:
        """Get notes directory path"""
        return Path(os.path.expanduser(self._config["notes_dir"]))
    
    @property
    def db_path(self) -> Path:
        """Get database file path"""
        return Path(os.path.expanduser(self._config["db_path"]))
    
    @property
    def editor(self) -> str:
        """Get preferred editor"""
        if self._config["editor"]:
            return self._config["editor"]
        # Auto-detect
        for env_var in ["VISUAL", "EDITOR"]:
            if os.environ.get(env_var):
                return os.environ[env_var]
        # Default editors by platform
        if os.name == "nt":
            return "notepad"
        return "nano"
    
    @property
    def ai_enabled(self) -> bool:
        """Check if AI features are enabled"""
        return self._config.get("ai", {}).get("enabled", False)


# Global config instance
_config_instance: Optional[Config] = None


def get_config(config_path: Optional[str] = None) -> Config:
    """Get global config instance"""
    global _config_instance
    if _config_instance is None or config_path:
        _config_instance = Config(config_path)
    return _config_instance
