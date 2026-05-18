# random-joke-cli

A **tiny** Python CLI that fetches a random joke from the [JokeAPI](https://v2.jokeapi.dev) and prints it.

## Features
- No external dependencies (uses only the Python standard library).
- Works on Windows, macOS, and Linux.
- One‑file implementation – copy `joke_cli.py` and run.

## Usage
```bash
# Clone or copy the repository
$ python3 joke_cli.py
```
The script will output a joke (single‑line or two‑part) directly to the terminal.

## How it works
`joke_cli.py` sends a GET request to `https://v2.jokeapi.dev/joke/Any?type=single,twopart` using `urllib.request`. The JSON response is parsed, and the joke is formatted for display.

## License
MIT – see the LICENSE file in the repository (optional for tiny projects).
