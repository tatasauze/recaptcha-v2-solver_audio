import httpx

class WitHandler:
    """
    Handles interactions with the wit.ai API for audio transcription.
    """
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("wit.ai API key is required.")
        self.api_key = api_key
        self.api_url = "https://api.wit.ai/speech"

    async def transcribe(self, audio_content: bytes) -> str:
        """
        Sends audio content to the wit.ai API and returns the transcription.
        """
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'audio/mpeg3',
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(self.api_url, headers=headers, content=audio_content)
            response.raise_for_status()

            # The response is a series of JSON objects, we need the last one which contains the final transcription.
            last_line = response.text.strip().split('\r\n')[-1]
            # A typical final response looks like: {"text":"12345","is_final":true}
            # We need to parse this and extract the text.
            import json
            transcription_data = json.loads(last_line)
            if "text" in transcription_data:
                return transcription_data["text"]
            else:
                raise Exception(f"Failed to get transcription from wit.ai. Response: {response.text}")
