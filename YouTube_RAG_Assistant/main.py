"""Entry point for the YouTube RAG assistant."""

from pathlib import Path

from dotenv import load_dotenv


def main():
    """Load configuration; the RAG workflow can be connected here."""
    load_dotenv(Path(__file__).resolve().parent / ".env")


if __name__ == "__main__":
    main()
