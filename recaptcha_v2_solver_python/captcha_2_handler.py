import asyncio
import httpx
from playwright.async_api import Page

class Captcha2Handler:
    """
    Handles interactions with the 2Captcha API.
    """
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("2Captcha API key is required.")
        self.api_key = api_key
        self.in_url = "https://2captcha.com/in.php"
        self.res_url = "https://2captcha.com/res.php"

    async def get_sitekey(self, page: Page) -> str:
        """
        Finds the reCAPTCHA sitekey on the page.
        It's usually in a div with class 'g-recaptcha'.
        """
        element = await page.wait_for_selector('.g-recaptcha')
        sitekey = await element.get_attribute('data-sitekey')
        if not sitekey:
            raise Exception("Could not find reCAPTCHA sitekey on the page.")
        return sitekey

    async def solve(self, sitekey: str, url: str) -> str:
        """
        Sends a reCAPTCHA to 2Captcha for solving and polls for the result.
        """
        # 1. Send the initial request to get a request ID
        params = {
            'key': self.api_key,
            'method': 'userrecaptcha',
            'googlekey': sitekey,
            'pageurl': url,
            'json': 1
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(self.in_url, params=params)
            response.raise_for_status()
            initial_data = response.json()

            if initial_data.get('status') != 1:
                raise Exception(f"2Captcha failed to queue request: {initial_data.get('request')}")

            request_id = initial_data.get('request')
            print(f"2Captcha request ID: {request_id}")

            # 2. Poll for the result
            res_params = {
                'key': self.api_key,
                'action': 'get',
                'id': request_id,
                'json': 1
            }
            while True:
                await asyncio.sleep(5) # Polling interval
                res_response = await client.get(self.res_url, params=res_params)
                res_response.raise_for_status()
                result_data = res_response.json()

                if result_data.get('status') == 1:
                    print("2Captcha solved successfully.")
                    return result_data.get('request') # This is the g-recaptcha-response token
                elif result_data.get('request') == 'CAPCHA_NOT_READY':
                    print("2Captcha not ready, polling again...")
                else:
                    raise Exception(f"2Captcha failed to solve: {result_data.get('request')}")

# async def main():
#     """
#     Main function to test Captcha2Handler.
#     """
#     # THIS REQUIRES A VALID 2CAPTCHA API KEY
#     API_KEY = "YOUR_2CAPTCHA_API_KEY"
#     TARGET_URL = "https://www.google.com/recaptcha/api2/demo"
#
#     handler = Captcha2Handler(api_key=API_KEY)
#     from .browser_handler import BrowserHandler
#     browser_handler = BrowserHandler(headless=True)
#
#     try:
#         await browser_handler.launch_browser()
#         page = await browser_handler.new_page()
#         await browser_handler.goto_url(page, TARGET_URL)
#
#         sitekey = await handler.get_sitekey(page)
#         print(f"Found sitekey: {sitekey}")
#
#         token = await handler.solve(sitekey, TARGET_URL)
#         print(f"Got reCAPTCHA token: {token}")
#
#     except Exception as e:
#         print(f"An error occurred: {e}")
#     finally:
#         await browser_handler.close_browser()
#
# if __name__ == "__main__":
#     asyncio.run(main())
