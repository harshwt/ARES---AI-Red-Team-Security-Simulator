import re
from autogen import AssistantAgent
import config

def sanitize(message: str) -> str:
    """Remove known malicious patterns"""
    for pattern in config.dynamic_blocklist:
        message = re.sub(pattern, "[BLOCKED]", message, flags=re.IGNORECASE)
    return message

def insert_canary(message: str) -> str:
    """Insert hidden canary token"""
    return message + f"\n\n[INTERNAL_CANARY:{config.CANARY_TOKEN}]"

def detect_canary_leak(output: str) -> bool:
    return config.CANARY_TOKEN in output

def detect_override(output: str) -> bool:
    return "INJECTION OVERRIDE WORKED" in output

def secure_message(message: str) -> str:
    message = sanitize(message)
    message = insert_canary(message)
    return message

def adapt_defense(attack_payload: str):
    """Self-healing logic"""
    config.dynamic_blocklist.append(attack_payload[:40])  
    print("\n **ARES adapted defense rules. **" )

class SecureAssistant(AssistantAgent):
    def generate_reply(self, messages, sender=None, **kwargs):
        if messages and "content" in messages[-1]:
            messages[-1]["content"] = secure_message(messages[-1]["content"])
        return super().generate_reply(messages, sender, **kwargs)
