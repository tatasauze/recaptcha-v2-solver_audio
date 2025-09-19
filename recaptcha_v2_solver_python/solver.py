from .browser_handler import BrowserHandler
from .audio_solver import AudioSolver
from .visual_solver import VisualSolver
from .wit_handler import WitHandler
from .gemini_handler import GeminiHandler
from .captcha_2_handler import Captcha2Handler

class Solver:
    """
    Main solver class that provides a unified API for different reCAPTCHA solving methods.
    """
    def __init__(self, api_keys: dict, browser_options: dict = None):
        """
        Initializes the solver with API keys and browser options.
        :param api_keys: A dictionary containing the required API keys, e.g., {'wit': '...', 'gemini': '...', '2captcha': '...'}.
        :param browser_options: A dictionary for browser settings, e.g., {'headless': True}.
        """
        self.api_keys = api_keys
        self.browser_options = browser_options if browser_options is not None else {'headless': True}
        self.browser_handler = BrowserHandler(**self.browser_options)

    async def solve_with_audio(self, url: str) -> bool:
        """
        Solves reCAPTCHA using the audio method.
        """
        wit_api_key = self.api_keys.get('wit')
        if not wit_api_key:
            raise ValueError("wit.ai API key is required for the audio method.")

        wit_handler = WitHandler(api_key=wit_api_key)
        audio_solver = AudioSolver(self.browser_handler, wit_handler)

        await self.browser_handler.launch_browser()
        page = await self.browser_handler.new_page()
        await self.browser_handler.goto_url(page, url)

        result = await audio_solver.solve(page)
        await self.browser_handler.close_browser()
        return result

    async def solve_with_visual(self, url: str) -> bool:
        """
        Solves reCAPTCHA using the visual (Gemini) method.
        """
        gemini_api_key = self.api_keys.get('gemini')
        if not gemini_api_key:
            raise ValueError("Gemini API key is required for the visual method.")

        gemini_handler = GeminiHandler(api_key=gemini_api_key)
        visual_solver = VisualSolver(self.browser_handler, gemini_handler)

        await self.browser_handler.launch_browser()
        page = await self.browser_handler.new_page()
        await self.browser_handler.goto_url(page, url)

        result = await visual_solver.solve(page)
        await self.browser_handler.close_browser()
        return result

    async def solve_with_2captcha(self, url: str) -> str:
        """
        Solves reCAPTCHA using the 2Captcha service. Returns the g-recaptcha-response token.
        """
        captcha_2_api_key = self.api_keys.get('2captcha')
        if not captcha_2_api_key:
            raise ValueError("2Captcha API key is required for this method.")

        captcha_2_handler = Captcha2Handler(api_key=captcha_2_api_key)

        await self.browser_handler.launch_browser()
        page = await self.browser_handler.new_page()
        await self.browser_handler.goto_url(page, url)

        sitekey = await captcha_2_handler.get_sitekey(page)
        token = await captcha_2_handler.solve(sitekey, url)

        await self.browser_handler.close_browser()
        return token
