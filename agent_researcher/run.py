import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from dotenv import load_dotenv
load_dotenv()

from agent_researcher.main import run

if __name__ == "__main__":
    run()
