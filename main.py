"""Main module for langchain-course."""

import os

from dotenv import load_dotenv

load_dotenv()


def main():
    """Main function for langchain-course."""
    print("Hello from langchain-course!")
    print("OpenAI API Key:", os.getenv("OPENAI_API_KEY"))
    print("Google API Key:", os.getenv("GOOGLE_API_KEY"))


if __name__ == "__main__":
    main()
