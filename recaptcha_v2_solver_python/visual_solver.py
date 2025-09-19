import asyncio
from .browser_handler import BrowserHandler
from .gemini_handler import GeminiHandler
from playwright.async_api import Page

class VisualSolver:
    """
    Solves reCAPTCHA v2 using the visual challenge method with Gemini.
    """
    def __init__(self, browser_handler: BrowserHandler, gemini_handler: GeminiHandler):
        self.browser_handler = browser_handler
        self.gemini_handler = gemini_handler

    async def solve(self, page: Page) -> bool:
        """
        Main method to orchestrate the visual solving process.
        """
        try:
            # 1. Find and click the reCAPTCHA checkbox
            anchor_iframe = await self.browser_handler.find_recaptcha_iframe(page)
            checkbox_selector = 'div.recaptcha-checkbox-border'
            await anchor_iframe.click(checkbox_selector)
            print("Clicked the reCAPTCHA checkbox.")

            # 2. Wait for the challenge iframe and get the challenge description
            await page.wait_for_timeout(2000)
            challenge_iframe = next(f for f in page.frames if 'api2/bframe' in f.url)

            challenge_description_selector = '.rc-imageselect-instructions'
            challenge_element = await challenge_iframe.wait_for_selector(challenge_description_selector)
            challenge_text = await challenge_element.text_content()
            print(f"Found visual challenge: {challenge_text}")

            # 3. Take a screenshot of the image grid
            image_grid_selector = '.rc-imageselect-table-44'
            image_grid = await challenge_iframe.wait_for_selector(image_grid_selector)
            screenshot_bytes = await image_grid.screenshot()

            # 4. Send to Gemini for analysis
            prompt = f"From the image, identify the zero-indexed numbers of the squares that contain a {challenge_text}. Provide the answer as a comma-separated list of numbers (e.g., 0,4,8)."
            gemini_response = await self.gemini_handler.analyze_image(screenshot_bytes, prompt)
            print(f"Gemini response: {gemini_response}")

            # 5. Click the identified squares
            tile_indices_to_click = [int(i.strip()) for i in gemini_response.split(',')]
            tiles = await challenge_iframe.query_selector_all('.rc-imageselect-tile')
            for index in tile_indices_to_click:
                if 0 <= index < len(tiles):
                    await tiles[index].click()

            # 6. Click verify and check for success
            await challenge_iframe.click('#recaptcha-verify-button')
            await page.wait_for_timeout(2000)
            is_solved = await anchor_iframe.get_attribute(checkbox_selector, 'aria-checked')
            return is_solved == 'true'

        except Exception as e:
            print(f"An error occurred during visual solving: {e}")
            return False

# async def main():
#     """
#     Main function to test VisualSolver.
#     """
#     # THIS REQUIRES A VALID GEMINI API KEY
#     GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
#
#     browser_handler = BrowserHandler(headless=True)
#     gemini_handler = GeminiHandler(api_key=GEMINI_API_KEY)
#     solver = VisualSolver(browser_handler, gemini_handler)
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
