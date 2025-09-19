# ReCaptcha V2 Solver

A collection of methods to solve Google ReCaptcha v2 challenges using different approaches. This project provides three different methods to bypass ReCaptcha:

## Available Methods

### 1. 🎧 Audio Challenge Method 
- Uses wit.ai to transcribe ReCaptcha audio challenges
- Requires FREE wit.ai API keys
- Average success rate: 70-80%

### 2. 👥 2Captcha Service
- Uses paid human captcha solving service
- Most reliable but costs money ($2.99 per 1000 solves)
- Requires 2captcha API key
- Success rate: 95%+

### 3. 🤖 Visual Challenge Method (Experimental)
- Uses AI (Gemini) to solve visual challenges
- Experimental and less reliable
- requires Free Gemini API key
- Success rate: varies

## Visual Challenge bypass demo: See Google Gemini solving Google ReCaptcha in action

![Visual Challenge Demo](./media/visual_challenge_demo.gif)

## Installation

```bash
npm install recaptcha-v2-solver
```

## Basic Usage Examples

### Audio Method
```javascript
const { generateCaptchaTokensWithAudio } = require('recaptcha-v2-solver');
const EventEmitter = require('events');

const eventEmitter = new EventEmitter();

eventEmitter.on('tokenGenerated', ({ token }) => {
    console.log('Got token:', token);
});

await generateCaptchaTokensWithAudio({
    eventEmitter,
    captchaUrl: 'https://your-target-website.com/page-with-recaptcha',
    wit: {
        apiKeys: ['YOUR_WIT_TOKEN']
    }
});
```

### Visual Method (Gemini)
```javascript
const { generateCaptchaTokensWithVisual } = require('recaptcha-v2-solver');
const EventEmitter = require('events');

const eventEmitter = new EventEmitter();

eventEmitter.on('tokenGenerated', ({ token }) => {
    console.log('Got token:', token);
});

await generateCaptchaTokensWithVisual({
    eventEmitter,
    captchaUrl: 'https://your-target-website.com/page-with-recaptcha',
    gemini: {
        apiKey: 'YOUR_GEMINI_API_KEY'
    }
});
```

### 2Captcha Method
```javascript
const { generateCaptchaTokensWith2Captcha } = require('recaptcha-v2-solver');
const EventEmitter = require('events');

const eventEmitter = new EventEmitter();

eventEmitter.on('tokenGenerated', ({ token }) => {
    console.log('Got token:', token);
});

await generateCaptchaTokensWith2Captcha({
    eventEmitter,
    captchaUrl: 'https://your-target-website.com/page-with-recaptcha',
    "2captcha": {
        apiKey: 'YOUR_2CAPTCHA_API_KEY'
    }
});
```

See [/examples](./examples) directory for more complete working examples.

## Events

Each solver emits the following events:

```javascript
// 1. Token successfully generated
solver.on('tokenGenerated', (data) => {
    console.log(data);
    // {
    //     token: "03AGdBq24PBgq_DRbWL..."  // reCAPTCHA token
    // }
});

// 2. Error during token generation
solver.on('tokenError', (data) => {
    console.log(data);
    // {
    //     error: "Failed to solve captcha: Network error"
    // }
});
```

## Configuration Options

Full configuration options with all possible settings:

```javascript
{
    eventEmitter: EventEmitter,          // Required: Event emitter instance
    captchaUrl: 'https://example.com',   // Required: URL of the page containing reCAPTCHA
    tokensToGenerate: 3,                 // Optional: Number of tokens to generate (default: Infinity)
    concurrentBrowsers: 2,               // Optional: Number of concurrent browser instances (default: 1)
    tabsPerBrowser: 1,                   // Optional: Tabs per browser (default: 1)
    
    // Browser settings
    browser: {
        headless: true,                  // Optional: Run in headless mode (default: true)
        executablePath: '/path/to/chrome',// Optional: Chrome executable path
        userAgents: ['Mozilla/5.0...']   // Optional: Array of user agents to rotate
    },
    
    // Proxy settings
    proxy: {
        enabled: false,                  // Optional: Enable proxy (default: false)
        host: 'proxy.example.com',       // Required if proxy enabled
        port: '8080',                    // Required if proxy enabled
        username: 'user',                // Optional: Proxy authentication
        password: 'pass'                 // Optional: Proxy authentication
    },
    
    // Logger settings
    logger: {
        level: 'info'                    // Optional: 'error' | 'warn' | 'info' | 'debug' | 'silent'
    },
    
    // Method-specific options:
    
    // Audio Method only:
    wit: {
        apiKeys: [                       // Required for Audio method: Array of wit.ai API keys
            'WIT_TOKEN_1',
            'WIT_TOKEN_2'
        ]
    },
    
    // Visual Method only:
    gemini: {
        apiKey: 'GEMINI_API_KEY',       // Required for Visual method: Gemini API key
        model: 'gemini-1.5-flash'       // Optional for Visual method: Gemini model (default: 'gemini-1.5-flash')
    },
    
    // 2Captcha Method only:
    "2captcha": {
        apiKey: '2CAPTCHA_API_KEY'      // Required for 2Captcha method: 2captcha API key
    }
}
```

## Notes

- Use proxies to prevent IP bans
- Rotate user agents and browser profiles
- Handle rate limiting appropriately
- Consider legal and ethical implications

## Disclaimer

This project is for educational purposes only. Use of automated systems to bypass CAPTCHAs may violate terms of service of some websites. Always ensure you have permission to use automated solutions on target websites.

---

# Python Version

This project also includes a full-featured Python version of the solver, which uses `playwright` for browser automation and provides an async API.

## Python Version Installation

1.  Ensure you have Python 3.8+ installed.
2.  Install the library directly from the git repository:

```bash
pip install git+https://github.com/njraladdin/recaptcha-v2-solver.git#egg=recaptcha-v2-solver-python&subdirectory=recaptcha_v2_solver_python
```

3. Install Playwright's browser dependencies:
```bash
playwright install --with-deps
```

## Python Version Basic Usage Examples

The Python version provides a unified `Solver` class. You can import it and use the desired method.

### Audio Method (wit.ai)
```python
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
```

### Visual Method (Gemini)
```python
import asyncio
from recaptcha_v2_solver_python import Solver

async def main():
    """
    Example of using the visual (Gemini) solver.
    """
    api_keys = {
        'gemini': 'YOUR_GEMINI_API_KEY'  # IMPORTANT: Replace with your actual Gemini API key
    }

    # Optional: configure browser options
    browser_options = {'headless': True}

    solver = Solver(api_keys=api_keys, browser_options=browser_options)

    try:
        print("Attempting to solve reCAPTCHA with visual method...")
        is_solved = await solver.solve_with_visual(url="https://www.google.com/recaptcha/api2/demo")

        if is_solved:
            print("reCAPTCHA solved successfully!")
        else:
            print("Failed to solve reCAPTCHA.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
```

### 2Captcha Method
```python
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
```
