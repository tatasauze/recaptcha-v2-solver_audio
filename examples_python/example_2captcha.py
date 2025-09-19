import asyncio
from recaptcha_v2_solver_python import Solver

async def main():
    """
    Example of using the 2Captcha solver.
    """
    api_keys = {
        '2captcha': 'YOUR_2CAPTCHA_API_KEY'  # IMPORTANT: Replace with your actual 2Captcha API key
    }

    # Optional: configure browser options
    browser_options = {'headless': True}

    solver = Solver(api_keys=api_keys, browser_options=browser_options)

    try:
        print("Attempting to solve reCAPTCHA with 2Captcha...")
        token = await solver.solve_with_2captcha(url="https://www.google.com/recaptcha/api2/demo")

        print(f"Successfully got g-recaptcha-response token: {token}")
        # Here you would typically take the token and submit the form it belongs to.

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
