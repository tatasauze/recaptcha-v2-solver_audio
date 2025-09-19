import asyncio
from .browser_handler import BrowserHandler
from .wit_handler import WitHandler
from playwright.async_api import Page
import httpx

class AudioSolver:
    """
    Solves reCAPTCHA v2 using the audio challenge method.
    """
    def __init__(self, browser_handler: BrowserHandler, wit_handler: WitHandler):
        self.browser_handler = browser_handler
        self.wit_handler = wit_handler

    async def solve(self, page: Page) -> bool:
        """
        Main method to orchestrate the audio solving process.
        """
        try:
            # 1. Find and click the reCAPTCHA checkbox
            anchor_iframe = await self.browser_handler.find_recaptcha_iframe(page)
            checkbox_selector = 'div.recaptcha-checkbox-border'
            await anchor_iframe.click(checkbox_selector)
            print("Clicked the reCAPTCHA checkbox.")

            # 2. Wait for the challenge iframe and switch to audio
            await page.wait_for_timeout(2000) # Wait for challenge to load
            challenge_iframe = next(f for f in page.frames if 'api2/bframe' in f.url)

            audio_button_selector = '#recaptcha-audio-button'
            await challenge_iframe.click(audio_button_selector)
            print("Switched to audio challenge.")

            # 3. Download audio and get transcription
            audio_url = await challenge_iframe.get_attribute('//audio[@id="audio-source"]', 'src')
            async with httpx.AsyncClient() as client:
                audio_response = await client.get(audio_url)
                audio_response.raise_for_status()

            transcription = await self.wit_handler.transcribe(audio_response.content)
            print(f"Got transcription: {transcription}")

            # 4. Submit transcription and verify
            await challenge_iframe.fill('#audio-response', transcription)
            await challenge_iframe.click('#recaptcha-verify-button')
            print("Submitted transcription and clicked verify.")

            # 5. Check for success
            await page.wait_for_timeout(2000)
            # A simple way to check for success is to see if the checkbox is checked.
            # The 'aria-checked' attribute will be 'true'.
            is_solved = await anchor_iframe.get_attribute(checkbox_selector, 'aria-checked')
            return is_solved == 'true'

        except Exception as e:
            print(f"An error occurred during audio solving: {e}")
            return False

# async def main():
#     """
#     Main function to test AudioSolver.
#     """
#     # THIS REQUIRES A VALID WIT.AI API KEY
#     WIT_API_KEY = "YOUR_WIT_AI_KEY"
#
#     browser_handler = BrowserHandler(headless=True)
#     wit_handler = WitHandler(api_key=WIT_API_KEY)
#     solver = AudioSolver(browser_handler, wit_handler)
#
#     try:
#         await browser_handler.launch_browser()
#         page = await browser_handler.new_page()
#         await browser_handler.goto_url(page, "https://www.google.com/recaptcha/api2/demo")
#
#         is_solved = await solver.solve(page)
#
#         if is_solved:
#             print("reCAPTCHA solved successfully!")
#         else:
#             print("Failed to solve reCAPTCHA.")
#
#     except Exception as e:
#         print(f"An error occurred: {e}")
#     finally:
#         await browser_handler.close_browser()
#
# if __name__ == "__main__":
#     asyncio.run(main())
