import asyncio
from playwright.async_api import async_playwright, Playwright, Browser, Page

class BrowserHandler:
    """
    Handles browser automation tasks using Playwright.
    """
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.playwright: Playwright | None = None
        self.browser: Browser | None = None

    async def launch_browser(self):
        """
        Launches a new browser instance.
        """
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=self.headless)
        return self.browser

    async def new_page(self) -> Page:
        """
        Creates a new page in the browser.
        """
        if not self.browser:
            raise Exception("Browser is not launched. Call launch_browser() first.")
        return await self.browser.new_page()

    async def goto_url(self, page: Page, url: str):
        """
        Navigates a page to a specific URL.
        """
        await page.goto(url)

    async def close_browser(self):
        """
        Closes the browser instance and stops Playwright.
        """
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def find_recaptcha_iframe(self, page: Page):
        """
        Finds the reCAPTCHA iframe on the page by recursively searching through all frames.
        """
        for frame in page.frames:
            if 'google.com/recaptcha' in frame.url and frame.url.startswith('https://www.google.com/recaptcha/api2/anchor'):
                return frame
        raise Exception("reCAPTCHA anchor iframe not found.")

async def main():
    """
    Main function to test BrowserHandler.
    """
    handler = BrowserHandler(headless=True)
    try:
        await handler.launch_browser()
        page = await handler.new_page()
        await handler.goto_url(page, "https://www.google.com/recaptcha/api2/demo")
        print("Successfully navigated to the reCAPTCHA demo page.")

        iframe = await handler.find_recaptcha_iframe(page)
        print(f"Found reCAPTCHA iframe with URL: {iframe.url}")

        # Check if the checkbox is visible in the iframe
        checkbox_selector = 'div.recaptcha-checkbox-border'
        await iframe.wait_for_selector(checkbox_selector, timeout=10000)
        print("reCAPTCHA checkbox is visible in the iframe.")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        await handler.close_browser()
        print("Browser closed.")

if __name__ == "__main__":
    asyncio.run(main())
