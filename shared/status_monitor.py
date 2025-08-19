#!/usr/bin/env python3
"""
QUBITGUARD - Status Monitoring System
Real-time monitoring of bot, dashboard, API, and database connections

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict
from enum import Enum
import json

class ServiceStatus(Enum):
    """Service status enumeration"""
    ONLINE = "online"
    OFFLINE = "offline"
    MAINTENANCE = "maintenance"
    ERROR = "error"
    UNKNOWN = "unknown"

@dataclass
class ServiceInfo:
    """Service status information"""
    status: ServiceStatus
    last_update: datetime
    uptime_start: Optional[datetime] = None
    error_message: Optional[str] = None
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}

class StatusMonitor:
    """
    Real-time status monitoring for all QUBITGUARD services
    
    Features:
    - Bot online/offline status
    - Dashboard availability
    - API connection status
    - Database connection health
    - Redis connection status
    - Fading indicators
    - Developer/maintenance mode detection
    """
    
    def __init__(self):
        self.services: Dict[str, ServiceInfo] = {
            "bot": ServiceInfo(ServiceStatus.OFFLINE, datetime.utcnow()),
            "dashboard": ServiceInfo(ServiceStatus.OFFLINE, datetime.utcnow()),
            "api": ServiceInfo(ServiceStatus.OFFLINE, datetime.utcnow()),
            "database": ServiceInfo(ServiceStatus.OFFLINE, datetime.utcnow()),
            "redis": ServiceInfo(ServiceStatus.OFFLINE, datetime.utcnow()),
        }
        
        self.developer_mode = False
        self.maintenance_mode = False
        
    def set_bot_status(self, online: bool, error: Optional[str] = None):
        """Update bot status"""
        if online:
            if self.services["bot"].status == ServiceStatus.OFFLINE:
                self.services["bot"].uptime_start = datetime.utcnow()
            self.services["bot"].status = ServiceStatus.ONLINE
            self.services["bot"].error_message = None
        else:
            self.services["bot"].status = ServiceStatus.OFFLINE
            self.services["bot"].error_message = error
            self.services["bot"].uptime_start = None
        
        self.services["bot"].last_update = datetime.utcnow()
    
    def set_dashboard_status(self, online: bool, error: Optional[str] = None):
        """Update dashboard status"""
        if online:
            if self.services["dashboard"].status == ServiceStatus.OFFLINE:
                self.services["dashboard"].uptime_start = datetime.utcnow()
            self.services["dashboard"].status = ServiceStatus.ONLINE
            self.services["dashboard"].error_message = None
        else:
            self.services["dashboard"].status = ServiceStatus.OFFLINE
            self.services["dashboard"].error_message = error
            self.services["dashboard"].uptime_start = None
        
        self.services["dashboard"].last_update = datetime.utcnow()
    
    def set_api_status(self, online: bool, error: Optional[str] = None):
        """Update API status"""
        if online:
            if self.services["api"].status == ServiceStatus.OFFLINE:
                self.services["api"].uptime_start = datetime.utcnow()
            self.services["api"].status = ServiceStatus.ONLINE
            self.services["api"].error_message = None
        else:
            self.services["api"].status = ServiceStatus.OFFLINE
            self.services["api"].error_message = error
            self.services["api"].uptime_start = None
        
        self.services["api"].last_update = datetime.utcnow()
    
    def set_database_status(self, online: bool, error: Optional[str] = None):
        """Update database status"""
        if online:
            if self.services["database"].status == ServiceStatus.OFFLINE:
                self.services["database"].uptime_start = datetime.utcnow()
            self.services["database"].status = ServiceStatus.ONLINE
            self.services["database"].error_message = None
        else:
            self.services["database"].status = ServiceStatus.OFFLINE
            self.services["database"].error_message = error
            self.services["database"].uptime_start = None
        
        self.services["database"].last_update = datetime.utcnow()
    
    def set_redis_status(self, online: bool, error: Optional[str] = None):
        """Update Redis status"""
        if online:
            if self.services["redis"].status == ServiceStatus.OFFLINE:
                self.services["redis"].uptime_start = datetime.utcnow()
            self.services["redis"].status = ServiceStatus.ONLINE
            self.services["redis"].error_message = None
        else:
            self.services["redis"].status = ServiceStatus.OFFLINE
            self.services["redis"].error_message = error
            self.services["redis"].uptime_start = None
        
        self.services["redis"].last_update = datetime.utcnow()
    
    def set_maintenance_mode(self, enabled: bool):
        """Set maintenance mode"""
        self.maintenance_mode = enabled
        if enabled:
            for service_name in self.services:
                if self.services[service_name].status == ServiceStatus.ONLINE:
                    self.services[service_name].status = ServiceStatus.MAINTENANCE
                    self.services[service_name].last_update = datetime.utcnow()
    
    def set_developer_mode(self, enabled: bool):
        """Set developer mode"""
        self.developer_mode = enabled
    
    def get_service_status(self, service: str) -> Optional[ServiceInfo]:
        """Get status of a specific service"""
        return self.services.get(service)
    
    def get_all_statuses(self) -> Dict[str, Dict[str, Any]]:
        """Get all service statuses"""
        result = {}
        for service_name, service_info in self.services.items():
            result[service_name] = {
                "status": service_info.status.value,
                "last_update": service_info.last_update.isoformat(),
                "uptime_start": service_info.uptime_start.isoformat() if service_info.uptime_start else None,
                "error_message": service_info.error_message,
                "metadata": service_info.metadata,
                "uptime_seconds": (
                    (datetime.utcnow() - service_info.uptime_start).total_seconds()
                    if service_info.uptime_start else None
                )
            }
        
        result["system"] = {
            "developer_mode": self.developer_mode,
            "maintenance_mode": self.maintenance_mode,
            "last_check": datetime.utcnow().isoformat()
        }
        
        return result
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall system health"""
        online_services = sum(
            1 for service in self.services.values()
            if service.status == ServiceStatus.ONLINE
        )
        
        total_services = len(self.services)
        health_percentage = (online_services / total_services) * 100
        
        # Determine overall status
        if self.maintenance_mode:
            overall_status = "maintenance"
        elif health_percentage >= 80:
            overall_status = "healthy"
        elif health_percentage >= 50:
            overall_status = "degraded"
        else:
            overall_status = "critical"
        
        return {
            "overall_status": overall_status,
            "health_percentage": health_percentage,
            "online_services": online_services,
            "total_services": total_services,
            "developer_mode": self.developer_mode,
            "maintenance_mode": self.maintenance_mode,
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def get_uptime_report(self) -> Dict[str, Any]:
        """Get detailed uptime report"""
        now = datetime.utcnow()
        report = {}
        
        for service_name, service_info in self.services.items():
            if service_info.uptime_start:
                uptime = now - service_info.uptime_start
                uptime_seconds = uptime.total_seconds()
                uptime_str = str(uptime).split('.')[0]  # Remove microseconds
            else:
                uptime_seconds = 0
                uptime_str = "Not running"
            
            report[service_name] = {
                "status": service_info.status.value,
                "uptime_seconds": uptime_seconds,
                "uptime_formatted": uptime_str,
                "last_update": service_info.last_update.isoformat(),
                "error_message": service_info.error_message
            }
        
        return report
    
    def get_status_indicators(self) -> Dict[str, str]:
        """Get visual status indicators for UI"""
        indicators = {}
        
        for service_name, service_info in self.services.items():
            if service_info.status == ServiceStatus.ONLINE:
                indicators[service_name] = "🟢"  # Green
            elif service_info.status == ServiceStatus.MAINTENANCE:
                indicators[service_name] = "🟡"  # Yellow
            elif service_info.status == ServiceStatus.ERROR:
                indicators[service_name] = "🔴"  # Red
            else:
                indicators[service_name] = "⚫"  # Black (offline)
        
        # Special indicators for modes
        if self.maintenance_mode:
            indicators["system"] = "🔧"  # Maintenance
        elif self.developer_mode:
            indicators["system"] = "🛠️"  # Developer
        else:
            indicators["system"] = "✅"  # Normal
        
        return indicators
    
    def export_status_json(self) -> str:
        """Export all status information as JSON"""
        data = {
            "services": {},
            "system": {
                "developer_mode": self.developer_mode,
                "maintenance_mode": self.maintenance_mode,
                "export_time": datetime.utcnow().isoformat()
            },
            "health": self.get_overall_health(),
            "indicators": self.get_status_indicators()
        }
        
        # Convert service info to serializable format
        for service_name, service_info in self.services.items():
            data["services"][service_name] = {
                "status": service_info.status.value,
                "last_update": service_info.last_update.isoformat(),
                "uptime_start": (
                    service_info.uptime_start.isoformat() 
                    if service_info.uptime_start else None
                ),
                "error_message": service_info.error_message,
                "metadata": service_info.metadata
            }
        
        return json.dumps(data, indent=2)
    
    async def health_check_loop(self, interval: int = 30):
        """Continuous health check loop"""
        while True:
            try:
                # This would typically ping services to verify they're responsive
                # For now, we just update the last check time
                for service_info in self.services.values():
                    if service_info.status == ServiceStatus.ONLINE:
                        # Could add actual health checks here
                        pass
                
                await asyncio.sleep(interval)
                
            except Exception as e:
                # Log error but don't crash the health check
                print(f"Health check error: {e}")
                await asyncio.sleep(interval)
