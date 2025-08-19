#!/usr/bin/env python3
"""
QUBITGUARD - Configuration Management System
Centralized configuration with environment variable support

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import os
from typing import Optional, Dict, Any
from dataclasses import dataclass
from pathlib import Path

@dataclass
class BotConfig:
    """Discord bot configuration"""
    token: str
    client_id: int
    client_secret: str
    owner_id: int
    prefix: str = "!"
    
@dataclass 
class DatabaseConfig:
    """Database configuration"""
    url: str
    echo: bool = False
    pool_size: int = 10
    max_overflow: int = 20

@dataclass
class RedisConfig:
    """Redis configuration"""
    url: str
    decode_responses: bool = True

@dataclass
class QuantumConfig:
    """Quantum verification system configuration"""
    key_seed: str
    expiry_minutes: int = 15
    max_attempts: int = 3

@dataclass
class DeveloperConfig:
    """Developer mode configuration"""
    mode: bool = False
    maintenance_mode: bool = False
    debug_mode: bool = False

@dataclass
class APIConfig:
    """API configuration"""
    host: str = "0.0.0.0"
    port: int = 8080
    cors_origins: list = None

@dataclass
class DashboardConfig:
    """Dashboard configuration"""
    port: int = 3000
    nextauth_secret: str = ""
    nextauth_url: str = "http://localhost:3000"

@dataclass
class MusicConfig:
    """Music system configuration"""
    spotify_client_id: Optional[str] = None
    spotify_client_secret: Optional[str] = None
    youtube_api_key: Optional[str] = None

@dataclass
class AIConfig:
    """AI moderation configuration"""
    openai_api_key: Optional[str] = None
    perspective_api_key: Optional[str] = None

@dataclass
class Config:
    """Main configuration object"""
    bot: BotConfig
    database: DatabaseConfig
    redis: RedisConfig
    quantum: QuantumConfig
    developer: DeveloperConfig
    api: APIConfig
    dashboard: DashboardConfig
    music: MusicConfig
    ai: AIConfig
    
    copyright: str = "©2025 QUBITGUARD Was Made With 💚 For The Discord Community"

def load_config() -> Config:
    """Load configuration from environment variables"""
    
    # Ensure required environment variables exist
    required_vars = [
        'DISCORD_BOT_TOKEN',
        'DISCORD_CLIENT_ID',
        'DISCORD_CLIENT_SECRET',
        'BOT_OWNER_ID'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
    
    # Load bot configuration
    bot_config = BotConfig(
        token=os.getenv('DISCORD_BOT_TOKEN'),
        client_id=int(os.getenv('DISCORD_CLIENT_ID')),
        client_secret=os.getenv('DISCORD_CLIENT_SECRET'),
        owner_id=int(os.getenv('BOT_OWNER_ID')),
        prefix=os.getenv('BOT_PREFIX', '!')
    )
    
    # Load database configuration
    database_config = DatabaseConfig(
        url=os.getenv('DATABASE_URL', 'sqlite:///data/qubitguard.db'),
        echo=os.getenv('DATABASE_ECHO', 'false').lower() == 'true',
        pool_size=int(os.getenv('DATABASE_POOL_SIZE', '10')),
        max_overflow=int(os.getenv('DATABASE_MAX_OVERFLOW', '20'))
    )
    
    # Load Redis configuration
    redis_config = RedisConfig(
        url=os.getenv('REDIS_URL', 'redis://localhost:6379'),
        decode_responses=os.getenv('REDIS_DECODE_RESPONSES', 'true').lower() == 'true'
    )
    
    # Load quantum configuration
    quantum_config = QuantumConfig(
        key_seed=os.getenv('QUANTUM_KEY_SEED', 'default_quantum_seed_change_me'),
        expiry_minutes=int(os.getenv('VERIFICATION_EXPIRE_MINUTES', '15')),
        max_attempts=int(os.getenv('VERIFICATION_MAX_ATTEMPTS', '3'))
    )
    
    # Load developer configuration
    developer_config = DeveloperConfig(
        mode=os.getenv('DEVELOPER_MODE', 'false').lower() == 'true',
        maintenance_mode=os.getenv('MAINTENANCE_MODE', 'false').lower() == 'true',
        debug_mode=os.getenv('DEBUG_MODE', 'false').lower() == 'true'
    )
    
    # Load API configuration
    api_config = APIConfig(
        host=os.getenv('API_HOST', '0.0.0.0'),
        port=int(os.getenv('API_PORT', '8080')),
        cors_origins=os.getenv('API_CORS_ORIGINS', '').split(',') if os.getenv('API_CORS_ORIGINS') else ['*']
    )
    
    # Load dashboard configuration
    dashboard_config = DashboardConfig(
        port=int(os.getenv('DASHBOARD_PORT', '3000')),
        nextauth_secret=os.getenv('NEXTAUTH_SECRET', ''),
        nextauth_url=os.getenv('NEXTAUTH_URL', 'http://localhost:3000')
    )
    
    # Load music configuration
    music_config = MusicConfig(
        spotify_client_id=os.getenv('SPOTIFY_CLIENT_ID'),
        spotify_client_secret=os.getenv('SPOTIFY_CLIENT_SECRET'),
        youtube_api_key=os.getenv('YOUTUBE_API_KEY')
    )
    
    # Load AI configuration
    ai_config = AIConfig(
        openai_api_key=os.getenv('OPENAI_API_KEY'),
        perspective_api_key=os.getenv('PERSPECTIVE_API_KEY')
    )
    
    return Config(
        bot=bot_config,
        database=database_config,
        redis=redis_config,
        quantum=quantum_config,
        developer=developer_config,
        api=api_config,
        dashboard=dashboard_config,
        music=music_config,
        ai=ai_config,
        copyright=os.getenv('COPYRIGHT', "©2025 QUBITGUARD Was Made With 💚 For The Discord Community")
    )
