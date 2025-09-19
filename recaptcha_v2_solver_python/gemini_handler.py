import google.generativeai as genai

class GeminiHandler:
    """
    Handles interactions with the Google Gemini API for image analysis.
    """
    def __init__(self, api_key: str, model: str = "gemini-1.5-flash"):
        if not api_key:
            raise ValueError("Gemini API key is required.")
        self.api_key = api_key
        self.model_name = model
        genai.configure(api_key=self.api_key)

    async def analyze_image(self, image_bytes: bytes, prompt: str) -> str:
        """
        Sends an image and a prompt to the Gemini API and returns the response text.
        """
        model = genai.GenerativeModel(self.model_name)

        image_part = {
            "mime_type": "image/png",
            "data": image_bytes
        }

        response = await model.generate_content_async([prompt, image_part])
        return response.text
