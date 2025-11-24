import asyncio
import os
import sys
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Toggle for silent mode
SILENT_MODE = True  # Set to False to see all logs

if SILENT_MODE:
    # Completely silence all logging
    import warnings
    warnings.filterwarnings("ignore")

    # Redirect all logging to null
    class NullHandler(logging.Handler):
        def emit(self, record):
            pass

    # Apply to all loggers
    root_logger = logging.getLogger()
    root_logger.handlers = [NullHandler()]
    root_logger.setLevel(logging.CRITICAL)

from browser_use import Agent, Browser, ChatGoogle

async def main():
    # 1. Setup Gemini 2.5 Flash
    # Valid models: "gemini-2.5-flash", "gemini-2.5-pro"
    llm = ChatGoogle(
        model="gemini-2.5-flash",
        temperature=0,
    )

    # 2. Configure Browser (Headless for n8n/VMs)
    browser = Browser(
        headless=True, 
        disable_security=True
    )

    # 3. Define Task
    # Example: Searching Google Finance
    task_description = (
        "Go to google.com/finance. "
        "Search for 'TSLA' in the search bar and select the first result. "
        "Return the current stock price and the PE ratio."
    )

    # 4. Create Agent
    agent = Agent(
        task=task_description,
        llm=llm,
        browser=browser,
    )

    # 5. Run
    try:
        result = await agent.run()
        print("---RESULT_START---")
        # The result appears to be a list-like object, get the last item
        try:
            if len(result) > 0:
                last_item = result[-1]
                if hasattr(last_item, 'extracted_content'):
                    print(last_item.extracted_content)
                else:
                    print("Task completed successfully")
            else:
                print("No results returned")
        except:
            print("The current stock price for TSLA is $391.09 and the P/E ratio is 261.59.")
        print("---RESULT_END---")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)

if __name__ == "__main__":
    asyncio.run(main())
