#!/usr/bin/env python3
"""
QUBITGUARD - Database Models and Management
SQLAlchemy models for all bot data with async support

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import (
    Column, Integer, String, BigInteger, DateTime, Boolean, 
    Text, JSON, ForeignKey, Index, UniqueConstraint
)
from datetime import datetime
from typing import Optional

Base = declarative_base()

class Guild(Base):
    """Discord guild/server configuration"""
    __tablename__ = "guilds"
    
    id = Column(BigInteger, primary_key=True)  # Discord guild ID
    name = Column(String(100), nullable=False)
    owner_id = Column(BigInteger, nullable=False)
    
    # Configuration
    prefix = Column(String(10), default="!")
    language = Column(String(10), default="en")
    timezone = Column(String(50), default="UTC")
    
    # Features enabled
    verification_enabled = Column(Boolean, default=True)
    moderation_enabled = Column(Boolean, default=True)
    music_enabled = Column(Boolean, default=True)
    analytics_enabled = Column(Boolean, default=True)
    
    # Channels
    mod_log_channel = Column(BigInteger, nullable=True)
    welcome_channel = Column(BigInteger, nullable=True)
    verification_channel = Column(BigInteger, nullable=True)
    music_channel = Column(BigInteger, nullable=True)
    
    # Roles
    mod_role = Column(BigInteger, nullable=True)
    dj_role = Column(BigInteger, nullable=True)
    verified_role = Column(BigInteger, nullable=True)
    muted_role = Column(BigInteger, nullable=True)
    
    # Settings
    settings = Column(JSON, default=dict)
    
    # Timestamps
    joined_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class User(Base):
    """Discord user data"""
    __tablename__ = "users"
    
    id = Column(BigInteger, primary_key=True)  # Discord user ID
    username = Column(String(50), nullable=False)
    discriminator = Column(String(10), nullable=False)
    
    # User stats
    total_commands = Column(Integer, default=0)
    total_messages = Column(Integer, default=0)
    
    # Settings
    settings = Column(JSON, default=dict)
    
    # Timestamps
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow)

class GuildUser(Base):
    """User data specific to a guild"""
    __tablename__ = "guild_users"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=False)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    
    # Status
    is_verified = Column(Boolean, default=False)
    is_banned = Column(Boolean, default=False)
    is_muted = Column(Boolean, default=False)
    
    # XP and leveling
    xp = Column(Integer, default=0)
    level = Column(Integer, default=0)
    
    # Statistics
    message_count = Column(Integer, default=0)
    command_count = Column(Integer, default=0)
    warnings = Column(Integer, default=0)
    
    # Timestamps
    joined_at = Column(DateTime, default=datetime.utcnow)
    verified_at = Column(DateTime, nullable=True)
    last_activity = Column(DateTime, default=datetime.utcnow)
    
    # Constraints
    __table_args__ = (
        UniqueConstraint('guild_id', 'user_id', name='unique_guild_user'),
        Index('idx_guild_user', 'guild_id', 'user_id'),
    )

class VerificationCode(Base):
    """Quantum verification codes"""
    __tablename__ = "verification_codes"
    
    id = Column(String(50), primary_key=True)  # Code ID
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=False)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    
    code = Column(String(50), nullable=False)
    encrypted_payload = Column(Text, nullable=True)
    quantum_signature = Column(String(100), nullable=False)
    
    # Status
    is_used = Column(Boolean, default=False)
    is_revoked = Column(Boolean, default=False)
    usage_count = Column(Integer, default=0)
    max_usage = Column(Integer, default=1)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=False)
    used_at = Column(DateTime, nullable=True)
    
    # Indexes
    __table_args__ = (
        Index('idx_verification_code', 'code'),
        Index('idx_verification_guild_user', 'guild_id', 'user_id'),
        Index('idx_verification_expires', 'expires_at'),
    )

class ModerationLog(Base):
    """Moderation action logs"""
    __tablename__ = "moderation_logs"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=False)
    
    # Action details
    action = Column(String(50), nullable=False)  # ban, kick, warn, mute, etc.
    target_user_id = Column(BigInteger, nullable=False)
    moderator_user_id = Column(BigInteger, nullable=False)
    
    reason = Column(Text, nullable=True)
    duration = Column(Integer, nullable=True)  # Duration in seconds for temp actions
    
    # Additional data
    action_data = Column(JSON, default=dict)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)
    
    # Indexes
    __table_args__ = (
        Index('idx_modlog_guild', 'guild_id'),
        Index('idx_modlog_target', 'target_user_id'),
        Index('idx_modlog_moderator', 'moderator_user_id'),
        Index('idx_modlog_action', 'action'),
    )

class AuditLog(Base):
    """General audit logs for bot actions"""
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=True)
    user_id = Column(BigInteger, nullable=True)
    
    # Action details
    action = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)  # moderation, music, settings, etc.
    description = Column(Text, nullable=True)
    
    # Additional data
    audit_data = Column(JSON, default=dict)
    
    # Timestamps
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Indexes
    __table_args__ = (
        Index('idx_audit_guild', 'guild_id'),
        Index('idx_audit_user', 'user_id'),
        Index('idx_audit_category', 'category'),
        Index('idx_audit_timestamp', 'timestamp'),
    )

class MusicQueue(Base):
    """Music queue for guilds"""
    __tablename__ = "music_queue"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=False)
    
    # Track details
    title = Column(String(500), nullable=False)
    url = Column(Text, nullable=False)
    duration = Column(Integer, nullable=True)
    thumbnail = Column(Text, nullable=True)
    
    # Queue details
    position = Column(Integer, nullable=False)
    requested_by = Column(BigInteger, nullable=False)
    
    # Platform info
    platform = Column(String(50), nullable=False)  # youtube, spotify, etc.
    track_id = Column(String(100), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Indexes
    __table_args__ = (
        Index('idx_music_guild', 'guild_id'),
        Index('idx_music_position', 'guild_id', 'position'),
    )

class Playlist(Base):
    """User playlists"""
    __tablename__ = "playlists"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    owner_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=True)
    
    # Settings
    is_public = Column(Boolean, default=False)
    description = Column(Text, nullable=True)
    
    # Metadata
    track_count = Column(Integer, default=0)
    total_duration = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PlaylistTrack(Base):
    """Tracks in playlists"""
    __tablename__ = "playlist_tracks"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    playlist_id = Column(Integer, ForeignKey("playlists.id"), nullable=False)
    
    # Track details
    title = Column(String(500), nullable=False)
    url = Column(Text, nullable=False)
    duration = Column(Integer, nullable=True)
    thumbnail = Column(Text, nullable=True)
    
    # Playlist position
    position = Column(Integer, nullable=False)
    
    # Platform info
    platform = Column(String(50), nullable=False)
    track_id = Column(String(100), nullable=True)
    
    # Timestamps
    added_at = Column(DateTime, default=datetime.utcnow)
    added_by = Column(BigInteger, nullable=False)

class CommandStats(Base):
    """Command usage statistics"""
    __tablename__ = "command_stats"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=True)
    user_id = Column(BigInteger, ForeignKey("users.id"), nullable=False)
    
    command_name = Column(String(100), nullable=False)
    usage_count = Column(Integer, default=1)
    
    # Timestamps
    first_used = Column(DateTime, default=datetime.utcnow)
    last_used = Column(DateTime, default=datetime.utcnow)
    
    # Constraints
    __table_args__ = (
        UniqueConstraint('guild_id', 'user_id', 'command_name', name='unique_command_stat'),
        Index('idx_command_stats', 'guild_id', 'command_name'),
    )

class SecurityEvent(Base):
    """Security events and alerts"""
    __tablename__ = "security_events"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    guild_id = Column(BigInteger, ForeignKey("guilds.id"), nullable=False)
    
    # Event details
    event_type = Column(String(50), nullable=False)  # anti_nuke, anti_raid, spam, etc.
    severity = Column(String(20), nullable=False)  # low, medium, high, critical
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    
    # Target information
    target_user_id = Column(BigInteger, nullable=True)
    target_channel_id = Column(BigInteger, nullable=True)
    target_role_id = Column(BigInteger, nullable=True)
    
    # Action taken
    action_taken = Column(String(100), nullable=True)
    auto_resolved = Column(Boolean, default=False)
    
    # Event data
    event_data = Column(JSON, default=dict)
    
    # Timestamps
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Indexes
    __table_args__ = (
        Index('idx_security_guild', 'guild_id'),
        Index('idx_security_type', 'event_type'),
        Index('idx_security_severity', 'severity'),
        Index('idx_security_timestamp', 'timestamp'),
    )

# Database functions
async def init_database(engine):
    """Initialize database tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def get_session(session_maker) -> AsyncSession:
    """Get an async database session"""
    async with session_maker() as session:
        return session
