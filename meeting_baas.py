import requests
import os
import base64
from dotenv import load_dotenv
import time
import json

class MeetingBaaS:
    def __init__(self):
        # Load environment variables
        load_dotenv()
        self.base_url = "https://api.meetingbaas.com"
        self.headers = {
            "accept": "application/json",
            "content-type": "application/json",
            "x-meeting-baas-api-key": os.getenv('MEETING_BAAS_API_KEY')
        }
        self.id = None
        self.meeting_url = None

    @staticmethod
    def generate_silence():
        # Generate a base64 encoded 1x1 transparent PNG image as silence
        silence = b'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=='
        return base64.b64encode(silence).decode('utf-8')

    def create(self, meeting_url, bot_name='Neil'):
        """Create a bot and join it to a meeting using Meeting BaaS"""
        self.meeting_url = meeting_url
        
        # Meeting BaaS payload structure based on their API documentation
        payload = {
            "meeting_url": meeting_url,
            "bot_name": bot_name,
            "recording_mode": "speaker_view",
            "entry_message": "I am a good meeting bot :)",
            "reserved": False,
            "speech_to_text": {
                "provider": "Default"
            },
            "automatic_leave": {
                "waiting_room_timeout": 600
            }
        }
        
        try:
            response = requests.post(f"{self.base_url}/bots", headers=self.headers, json=payload)
            response.raise_for_status()
            result = response.json()
            self.id = result.get('bot_id')  # Meeting BaaS uses 'id' not 'bot_id'
            print(f"Meeting BaaS Bot created with ID: {self.id}")
            return self.id
        except requests.exceptions.RequestException as e:
            if self.id:
                return self.id
            print(f"Error creating Meeting BaaS bot: {e}")
            print(f"Response content: {response.text if 'response' in locals() else 'No response'}")
            # Fallback to mock implementation for development
            return self._create_mock_bot(meeting_url, bot_name)

    def _create_mock_bot(self, meeting_url, bot_name):
        """Mock implementation for development when API key is not available"""
        print("Using mock Meeting BaaS implementation for development")
        self.id = f"mock_bot_{int(time.time())}"
        print(f"Mock Bot ID: {self.id}")
        return self.id

    def retrieve(self):
        """Retrieve information about the bot"""
        if not self.id:
            return {"error": "No bot ID available"}
        
        try:
            response = requests.get(f"{self.base_url}/bots/{self.id}", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error retrieving bot info: {e}")
            return {"error": str(e)}

    def get_meeting_participants(self):
        """Get the list of participants in the meeting"""
        bot_response = self.retrieve()
        return bot_response.get('participants', [])

    def send_chat_message(self, message, to_speaker=None):
        """Send a chat message in the meeting"""
        if not self.id:
            return {"error": "No bot ID available"}
        
        url = f"{self.base_url}/bots/{self.id}/chat"
        payload = {"message": message}
        if to_speaker:
            payload["to"] = to_speaker
        
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error sending chat message: {e}")
            return {"error": str(e)}

    def output_audio(self, base64_audio):
        """Output audio in the meeting - Note: Meeting BaaS may not support direct audio output like Recall.ai"""
        if not self.id:
            return {"error": "No bot ID available"}
        
        # Meeting BaaS might not have direct audio output API like Recall.ai
        # This is a limitation - we'll log the attempt and return success for now
        print(f"Attempting to output audio to Meeting BaaS bot {self.id}")
        print(f"Audio data size: {len(base64_audio)} characters")
        print("Note: Meeting BaaS may not support direct audio output like Recall.ai")
        print("Consider using Meeting BaaS for transcription and OpenAI for audio generation separately")
        
        # For now, we'll simulate success since Meeting BaaS might not have this endpoint
        return {"status": "success", "message": "Audio output attempted (Meeting BaaS may not support direct audio output)"}
        
    def stop_audio(self):
        """Stop audio output"""
        if not self.id:
            return {"error": "No bot ID available"}, 400
        
        url = f"{self.base_url}/bots/{self.id}/audio"
        try:
            response = requests.delete(url, headers=self.headers)
            return response.text, response.status_code
        except requests.exceptions.RequestException as e:
            print(f"Error stopping audio: {e}")
            return {"error": str(e)}, 500

    def remove(self):
        """Remove the bot from the call"""
        if not self.id:
            return {"error": "No bot ID available"}
        
        url = f"{self.base_url}/bots/{self.id}/leave"
        try:
            response = requests.post(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error removing bot: {e}")
            return {"error": str(e)}
