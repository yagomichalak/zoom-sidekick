import os
import time
from dotenv import load_dotenv

class MockBot:
    """
    Mock implementation that simulates bot functionality without external APIs.
    This is useful for development and testing.
    """
    
    def __init__(self):
        load_dotenv()
        self.meeting_url = None
        self.id = None
        self.is_connected = False
        
    def create(self, meeting_url, bot_name='Neil'):
        """Create a mock bot"""
        self.meeting_url = meeting_url
        self.id = f"mock_bot_{int(time.time())}"
        self.is_connected = True
        
        print(f"Mock Bot created with ID: {self.id}")
        print(f"Meeting URL: {meeting_url}")
        print("Note: This is a mock implementation for development/testing")
        
        return self.id
    
    def retrieve(self):
        """Retrieve bot information"""
        return {
            "id": self.id,
            "status": "connected" if self.is_connected else "disconnected",
            "meeting_url": self.meeting_url,
            "type": "mock"
        }
    
    def get_meeting_participants(self):
        """Get mock meeting participants"""
        return [
            {"name": "John Doe", "email": "john@example.com"},
            {"name": "Jane Smith", "email": "jane@example.com"},
            {"name": "Bot (Neil)", "email": "bot@example.com"}
        ]
    
    def send_chat_message(self, message, to_speaker=None):
        """Send mock chat message"""
        print(f"Mock: Sending chat message: {message}")
        if to_speaker:
            print(f"Mock: Message to {to_speaker}")
        return {"status": "success", "message": "Chat message sent (mock)"}
    
    def output_audio(self, base64_audio):
        """Mock audio output"""
        print(f"Mock: Attempting to output audio")
        print(f"Mock: Audio data size: {len(base64_audio)} characters")
        print("Mock: Audio would be played in the meeting")
        
        return {"status": "success", "message": "Audio output successful (mock)"}
    
    def stop_audio(self):
        """Stop mock audio"""
        print("Mock: Stopping audio output")
        return {"status": "success", "message": "Audio stopped (mock)"}
    
    def remove(self):
        """Remove mock bot"""
        print(f"Mock: Removing bot {self.id}")
        self.is_connected = False
        return {"status": "success", "message": "Bot removed (mock)"}
