import asyncio
from recaptcha_v2_solver_python import Solver

async def main():
    """
    Example of using the audio solver.
    """
    api_keys = {
        'wit': 'YOUR_WIT_AI_KEY'  # IMPORTANT: Replace with your actual wit.ai API key
    }

    # Optional: configure browser options
    browser_options = {'headless': True}

    solver = Solver(api_keys=api_keys, browser_options=browser_options)

    try:
        print("Attempting to solve reCAPTCHA with audio...")
        is_solved = await solver.solve_with_audio(url="https://www.google.com/recaptcha/api2/demo")

        if is_solved:
            print("reCAPTCHA solved successfully!")
        else:
            print("Failed to solve reCAPTCHA.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
