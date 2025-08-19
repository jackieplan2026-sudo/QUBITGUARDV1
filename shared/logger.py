#!/usr/bin/env python3
"""
QUBITGUARD - Advanced Logging System
Structured logging with multiple outputs and quantum-grade security

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import logging
import logging.handlers
import sys
import os
from pathlib import Path
from datetime import datetime
import structlog
from typing import Any, Dict

def setup_logging(level: str = "INFO", log_to_file: bool = True) -> structlog.stdlib.BoundLogger:
    """
    Set up structured logging for QUBITGUARD
    
    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_to_file: Whether to log to file in addition to console
        
    Returns:
        Configured structlog logger
    """
    
    # Ensure logs directory exists
    log_dir = Path(__file__).parent.parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    # Configure standard logging
    logging_level = getattr(logging, level.upper())
    
    # Create formatters
    console_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)8s | %(name)s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging_level)
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging_level)
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)
    
    # File handlers
    if log_to_file:
        # Main log file (rotating)
        main_log_file = log_dir / "qubitguard.log"
        main_handler = logging.handlers.RotatingFileHandler(
            main_log_file,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        main_handler.setLevel(logging_level)
        main_handler.setFormatter(file_formatter)
        root_logger.addHandler(main_handler)
        
        # Error log file
        error_log_file = log_dir / "errors.log"
        error_handler = logging.handlers.RotatingFileHandler(
            error_log_file,
            maxBytes=5 * 1024 * 1024,  # 5MB
            backupCount=3,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(file_formatter)
        root_logger.addHandler(error_handler)
    
    # Configure structlog
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="ISO"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer() if log_to_file else structlog.processors.KeyValueRenderer(),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    # Get the main logger
    logger = structlog.get_logger("QubitGuard")
    
    # Log initialization
    logger.info(
        "Logging system initialized",
        level=level,
        log_to_file=log_to_file,
        log_directory=str(log_dir)
    )
    
    return logger

def get_logger(name: str) -> structlog.stdlib.BoundLogger:
    """Get a logger for a specific component"""
    return structlog.get_logger(name)
