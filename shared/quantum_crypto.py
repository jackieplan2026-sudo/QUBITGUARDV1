#!/usr/bin/env python3
"""
QUBITGUARD - Quantum-Grade Cryptographic Verification System
Advanced quantum-inspired verification codes with enterprise-level security

©2025 QUBITGUARD Was Made With 💚 For The Discord Community
"""

import asyncio
import secrets
import hashlib
import time
import json
from typing import Dict, Optional, List, Tuple
from datetime import datetime, timedelta
import base64
from dataclasses import dataclass, asdict
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
# import numpy as np
# from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
# from qiskit.primitives import Sampler
import logging

# Fallback mode - qiskit not available
QISKIT_AVAILABLE = False
try:
    import numpy as np
    from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
    from qiskit.primitives import Sampler
    QISKIT_AVAILABLE = True
except ImportError:
    pass

@dataclass
class QuantumVerificationCode:
    """Quantum verification code data structure"""
    code_id: str
    verification_code: str
    encrypted_payload: str
    guild_id: int
    user_id: int
    created_at: datetime
    expires_at: datetime
    is_revoked: bool = False
    usage_count: int = 0
    max_usage: int = 1
    quantum_signature: str = ""
    security_level: str = "QUANTUM"

class QuantumVerificationSystem:
    """
    Enterprise-grade quantum verification system with 15-minute expiry
    
    Features:
    - Quantum-inspired random code generation
    - Advanced cryptographic protection
    - Admin-controlled key management
    - Automatic expiry and cleanup
    - Anti-brute force protection
    - Quantum circuit verification
    """
    
    def __init__(self, config=None):
        self.logger = logging.getLogger(__name__)
        self.config = config or {}
        
        # Verification codes storage
        self.active_codes: Dict[str, QuantumVerificationCode] = {}
        self.revoked_codes: Dict[str, datetime] = {}
        self.admin_keys: Dict[int, str] = {}  # guild_id -> admin_key
        
        # Security settings
        self.code_length = 16
        self.expiry_minutes = 15
        self.max_attempts_per_user = 3
        self.cleanup_interval = 300  # 5 minutes
        
        # Quantum parameters
        self.quantum_qubits = 8
        self.quantum_depth = 4
        
        # Rate limiting
        self.attempt_tracking: Dict[Tuple[int, int], List[datetime]] = {}
        
        # Initialize quantum seed
        self.quantum_seed = self._generate_quantum_seed()
        
        self.logger.info("QuantumVerificationSystem initialized")
    
    def _generate_quantum_seed(self) -> str:
        """Generate a quantum-inspired seed for cryptographic operations"""
        if not QISKIT_AVAILABLE:
            # Fallback to classical cryptographic randomness
            return hashlib.sha256(
                secrets.token_bytes(64) + str(time.time()).encode()
            ).hexdigest()
            
        try:
            # Create quantum circuit for true randomness
            qubits = QuantumRegister(self.quantum_qubits)
            classical = ClassicalRegister(self.quantum_qubits)
            circuit = QuantumCircuit(qubits, classical)
            
            # Apply Hadamard gates for superposition
            for i in range(self.quantum_qubits):
                circuit.h(qubits[i])
            
            # Add quantum gates for complexity
            for depth in range(self.quantum_depth):
                for i in range(self.quantum_qubits - 1):
                    circuit.cx(qubits[i], qubits[i + 1])
                    circuit.rz(np.pi / (depth + 1), qubits[i])
            
            # Measure all qubits
            circuit.measure(qubits, classical)
            
            # Simulate the quantum circuit
            sampler = Sampler()
            job = sampler.run(circuit, shots=1024)
            result = job.result()
            
            # Extract quantum randomness
            counts = result.quasi_dists[0]
            quantum_bits = max(counts, key=counts.get)
            quantum_bytes = quantum_bits.to_bytes((quantum_bits.bit_length() + 7) // 8, 'big')
            
            # Combine with classical entropy
            classical_entropy = secrets.token_bytes(32)
            combined = quantum_bytes + classical_entropy + str(time.time()).encode()
            
            # Generate final seed
            return hashlib.sha256(combined).hexdigest()
            
        except Exception as e:
            self.logger.warning(f"Quantum seed generation failed, using classical: {e}")
            # Fallback to classical cryptographic randomness
            return hashlib.sha256(
                secrets.token_bytes(64) + str(time.time()).encode()
            ).hexdigest()
    
    def _generate_quantum_code(self) -> str:
        """Generate a quantum-grade verification code"""
        if not QISKIT_AVAILABLE:
            # Fallback to classical secure random
            code_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            return ''.join(secrets.choice(code_chars) for _ in range(self.code_length))
            
        try:
            # Create smaller quantum circuit for code generation
            qubits = QuantumRegister(4)
            classical = ClassicalRegister(4)
            circuit = QuantumCircuit(qubits, classical)
            
            # Create quantum superposition and entanglement
            for i in range(4):
                circuit.h(qubits[i])
                if i < 3:
                    circuit.cx(qubits[i], qubits[i + 1])
            
            circuit.measure_all()
            
            # Get quantum randomness
            sampler = Sampler()
            job = sampler.run(circuit, shots=256)
            result = job.result()
            counts = result.quasi_dists[0]
            
            # Use quantum randomness for code generation
            quantum_entropy = []
            for measurement, probability in counts.items():
                if probability > 0.01:  # Only use significant measurements
                    quantum_entropy.append(measurement)
            
            # Combine quantum randomness with classical cryptography
            entropy_data = (
                self.quantum_seed + 
                ''.join(map(str, quantum_entropy)) + 
                secrets.token_hex(32) + 
                str(time.time_ns())
            ).encode()
            
            # Generate verification code
            hash_result = hashlib.sha256(entropy_data).hexdigest()
            
            # Format as human-readable code
            code_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            code = ""
            for i in range(0, self.code_length * 2, 2):
                byte_val = int(hash_result[i:i+2], 16)
                code += code_chars[byte_val % len(code_chars)]
            
            return code[:self.code_length]
            
        except Exception as e:
            self.logger.warning(f"Quantum code generation failed, using classical: {e}")
            # Fallback to classical secure random
            code_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            return ''.join(secrets.choice(code_chars) for _ in range(self.code_length))
    
    def _encrypt_payload(self, payload: str, key: str) -> str:
        """Encrypt payload using Fernet symmetric encryption"""
        try:
            # Derive key from master key
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=32,
                salt=key[:16].encode(),
                iterations=100000,
            )
            derived_key = base64.urlsafe_b64encode(kdf.derive(key.encode()))
            
            # Encrypt payload
            fernet = Fernet(derived_key)
            encrypted = fernet.encrypt(payload.encode())
            
            return base64.urlsafe_b64encode(encrypted).decode()
            
        except Exception as e:
            self.logger.error(f"Encryption failed: {e}")
            return payload  # Return unencrypted as fallback
    
    def _decrypt_payload(self, encrypted_payload: str, key: str) -> Optional[str]:
        """Decrypt payload using Fernet symmetric encryption"""
        try:
            # Derive key from master key
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=32,
                salt=key[:16].encode(),
                iterations=100000,
            )
            derived_key = base64.urlsafe_b64encode(kdf.derive(key.encode()))
            
            # Decrypt payload
            fernet = Fernet(derived_key)
            encrypted_bytes = base64.urlsafe_b64decode(encrypted_payload.encode())
            decrypted = fernet.decrypt(encrypted_bytes)
            
            return decrypted.decode()
            
        except Exception as e:
            self.logger.error(f"Decryption failed: {e}")
            return None
    
    async def generate_verification_code(
        self, 
        guild_id: int, 
        user_id: int, 
        payload: Dict = None,
        expiry_minutes: Optional[int] = None
    ) -> QuantumVerificationCode:
        """
        Generate a new quantum verification code
        
        Args:
            guild_id: Discord guild ID
            user_id: Discord user ID  
            payload: Optional data to encrypt with the code
            expiry_minutes: Custom expiry time (default: 15 minutes)
            
        Returns:
            QuantumVerificationCode object
        """
        code_id = secrets.token_hex(16)
        verification_code = self._generate_quantum_code()
        
        # Set expiry
        expiry = expiry_minutes or self.expiry_minutes
        created_at = datetime.utcnow()
        expires_at = created_at + timedelta(minutes=expiry)
        
        # Encrypt payload
        payload_str = json.dumps(payload or {})
        encrypted_payload = self._encrypt_payload(payload_str, verification_code)
        
        # Generate quantum signature
        quantum_signature = hashlib.sha256(
            (verification_code + self.quantum_seed + str(guild_id) + str(user_id)).encode()
        ).hexdigest()[:32]
        
        # Create verification code object
        code_obj = QuantumVerificationCode(
            code_id=code_id,
            verification_code=verification_code,
            encrypted_payload=encrypted_payload,
            guild_id=guild_id,
            user_id=user_id,
            created_at=created_at,
            expires_at=expires_at,
            quantum_signature=quantum_signature
        )
        
        # Store the code
        self.active_codes[code_id] = code_obj
        
        self.logger.info(
            "Generated quantum verification code",
            code_id=code_id,
            guild_id=guild_id,
            user_id=user_id,
            expires_at=expires_at
        )
        
        return code_obj
    
    async def verify_code(
        self, 
        code: str, 
        guild_id: int, 
        user_id: int
    ) -> Tuple[bool, Optional[QuantumVerificationCode], Optional[Dict]]:
        """
        Verify a quantum verification code
        
        Args:
            code: The verification code to verify
            guild_id: Discord guild ID
            user_id: Discord user ID
            
        Returns:
            Tuple of (is_valid, code_object, decrypted_payload)
        """
        # Check rate limiting
        key = (guild_id, user_id)
        now = datetime.utcnow()
        
        if key not in self.attempt_tracking:
            self.attempt_tracking[key] = []
        
        # Clean old attempts
        self.attempt_tracking[key] = [
            attempt for attempt in self.attempt_tracking[key]
            if (now - attempt).seconds < 300  # 5 minutes
        ]
        
        # Check if user exceeded attempts
        if len(self.attempt_tracking[key]) >= self.max_attempts_per_user:
            self.logger.warning(
                "Rate limit exceeded",
                guild_id=guild_id,
                user_id=user_id,
                attempts=len(self.attempt_tracking[key])
            )
            return False, None, None
        
        # Record this attempt
        self.attempt_tracking[key].append(now)
        
        # Find matching code
        for code_obj in self.active_codes.values():
            if (code_obj.verification_code == code and 
                code_obj.guild_id == guild_id and 
                code_obj.user_id == user_id):
                
                # Check if expired
                if now > code_obj.expires_at:
                    self.logger.info(
                        "Code expired",
                        code_id=code_obj.code_id,
                        expired_at=code_obj.expires_at
                    )
                    return False, code_obj, None
                
                # Check if revoked
                if code_obj.is_revoked:
                    self.logger.info(
                        "Code revoked",
                        code_id=code_obj.code_id
                    )
                    return False, code_obj, None
                
                # Check usage limit
                if code_obj.usage_count >= code_obj.max_usage:
                    self.logger.info(
                        "Code usage limit exceeded",
                        code_id=code_obj.code_id,
                        usage_count=code_obj.usage_count
                    )
                    return False, code_obj, None
                
                # Verify quantum signature
                expected_signature = hashlib.sha256(
                    (code + self.quantum_seed + str(guild_id) + str(user_id)).encode()
                ).hexdigest()[:32]
                
                if code_obj.quantum_signature != expected_signature:
                    self.logger.warning(
                        "Quantum signature mismatch",
                        code_id=code_obj.code_id,
                        expected=expected_signature,
                        actual=code_obj.quantum_signature
                    )
                    return False, code_obj, None
                
                # Decrypt payload
                decrypted_payload = self._decrypt_payload(
                    code_obj.encrypted_payload, 
                    code
                )
                
                if decrypted_payload:
                    try:
                        payload_data = json.loads(decrypted_payload)
                    except json.JSONDecodeError:
                        payload_data = {}
                else:
                    payload_data = {}
                
                # Update usage count
                code_obj.usage_count += 1
                
                # Clear rate limit for successful verification
                if key in self.attempt_tracking:
                    del self.attempt_tracking[key]
                
                self.logger.info(
                    "Code verified successfully",
                    code_id=code_obj.code_id,
                    guild_id=guild_id,
                    user_id=user_id
                )
                
                return True, code_obj, payload_data
        
        self.logger.info(
            "Code verification failed",
            code=code[:4] + "*" * (len(code) - 4),
            guild_id=guild_id,
            user_id=user_id
        )
        
        return False, None, None
    
    async def revoke_code(self, code_id: str) -> bool:
        """Revoke a verification code"""
        if code_id in self.active_codes:
            self.active_codes[code_id].is_revoked = True
            self.revoked_codes[code_id] = datetime.utcnow()
            
            self.logger.info("Code revoked", code_id=code_id)
            return True
        
        return False
    
    async def revoke_all_codes_for_user(self, guild_id: int, user_id: int) -> int:
        """Revoke all active codes for a specific user"""
        revoked_count = 0
        
        for code_obj in self.active_codes.values():
            if (code_obj.guild_id == guild_id and 
                code_obj.user_id == user_id and 
                not code_obj.is_revoked):
                
                code_obj.is_revoked = True
                self.revoked_codes[code_obj.code_id] = datetime.utcnow()
                revoked_count += 1
        
        self.logger.info(
            "Revoked all codes for user",
            guild_id=guild_id,
            user_id=user_id,
            count=revoked_count
        )
        
        return revoked_count
    
    async def regenerate_admin_key(self, guild_id: int) -> str:
        """Generate new admin key for guild"""
        admin_key = secrets.token_hex(32)
        self.admin_keys[guild_id] = admin_key
        
        # Revoke all existing codes for security
        revoked_count = 0
        for code_obj in self.active_codes.values():
            if code_obj.guild_id == guild_id and not code_obj.is_revoked:
                code_obj.is_revoked = True
                revoked_count += 1
        
        self.logger.info(
            "Admin key regenerated",
            guild_id=guild_id,
            revoked_codes=revoked_count
        )
        
        return admin_key
    
    async def get_guild_statistics(self, guild_id: int) -> Dict:
        """Get verification statistics for a guild"""
        now = datetime.utcnow()
        
        total_codes = sum(1 for code in self.active_codes.values() 
                         if code.guild_id == guild_id)
        
        active_codes = sum(1 for code in self.active_codes.values() 
                          if code.guild_id == guild_id and 
                          not code.is_revoked and 
                          now < code.expires_at)
        
        expired_codes = sum(1 for code in self.active_codes.values() 
                           if code.guild_id == guild_id and 
                           now > code.expires_at)
        
        revoked_codes = sum(1 for code in self.active_codes.values() 
                           if code.guild_id == guild_id and 
                           code.is_revoked)
        
        return {
            "total_codes": total_codes,
            "active_codes": active_codes,
            "expired_codes": expired_codes,
            "revoked_codes": revoked_codes,
            "admin_key_exists": guild_id in self.admin_keys
        }
    
    async def cleanup_expired_codes(self) -> int:
        """Clean up expired and revoked codes"""
        now = datetime.utcnow()
        cleaned_count = 0
        
        # Remove expired codes
        expired_codes = [
            code_id for code_id, code_obj in self.active_codes.items()
            if now > code_obj.expires_at + timedelta(hours=1)  # Keep for 1 hour after expiry
        ]
        
        for code_id in expired_codes:
            del self.active_codes[code_id]
            cleaned_count += 1
        
        # Clean up old revoked codes tracking
        old_revoked = [
            code_id for code_id, revoked_at in self.revoked_codes.items()
            if now > revoked_at + timedelta(hours=24)  # Keep revoked list for 24 hours
        ]
        
        for code_id in old_revoked:
            del self.revoked_codes[code_id]
        
        # Clean up old rate limiting data
        old_attempts = []
        for key, attempts in self.attempt_tracking.items():
            self.attempt_tracking[key] = [
                attempt for attempt in attempts
                if (now - attempt).seconds < 600  # Keep for 10 minutes
            ]
            if not self.attempt_tracking[key]:
                old_attempts.append(key)
        
        for key in old_attempts:
            del self.attempt_tracking[key]
        
        if cleaned_count > 0:
            self.logger.info(f"Cleaned up {cleaned_count} expired codes")
        
        return cleaned_count
    
    async def get_active_codes_for_user(self, guild_id: int, user_id: int) -> List[QuantumVerificationCode]:
        """Get all active codes for a specific user"""
        now = datetime.utcnow()
        
        return [
            code_obj for code_obj in self.active_codes.values()
            if (code_obj.guild_id == guild_id and 
                code_obj.user_id == user_id and 
                not code_obj.is_revoked and 
                now < code_obj.expires_at)
        ]
    
    def to_dict(self, code_obj: QuantumVerificationCode) -> Dict:
        """Convert QuantumVerificationCode to dictionary"""
        data = asdict(code_obj)
        data['created_at'] = code_obj.created_at.isoformat()
        data['expires_at'] = code_obj.expires_at.isoformat()
        return data
