#!/usr/bin/env python3
"""random-joke-cli
A minimal CLI that prints a random joke from JokeAPI.

Run with:
    python3 joke_cli.py
"""

import json
import sys
import urllib.request

API_URL = "https://v2.jokeapi.dev/joke/Any?type=single,twopart"


def fetch_joke() -> dict:
    """Fetch a joke JSON object from the JokeAPI."""
    try:
        with urllib.request.urlopen(API_URL) as response:
            if response.status != 200:
                raise RuntimeError(f"API returned status {response.status}")
            data = response.read().decode("utf-8")
            return json.loads(data)
    except Exception as exc:
        sys.stderr.write(f"Error fetching joke: {exc}\n")
        sys.exit(1)


def format_joke(joke: dict) -> str:
    """Return a printable string based on the joke type."""
    if joke.get("type") == "single":
        return joke.get("joke", "[No joke text]")
    elif joke.get("type") == "twopart":
        setup = joke.get("setup", "[No setup]")
        delivery = joke.get("delivery", "[No delivery]")
        return f"{setup}\n{delivery}"
    else:
        return "[Unsupported joke format]"


def main() -> None:
    joke_data = fetch_joke()
    # If the API returns an error flag, retry once
    if joke_data.get("error"):
        sys.stderr.write("API reported an error, retrying...\n")
        joke_data = fetch_joke()
    print(format_joke(joke_data))


if __name__ == "__main__":
    main()
