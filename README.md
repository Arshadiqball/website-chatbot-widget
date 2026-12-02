# Website Chatbot Widget

A website chatbot widget. The embed config names the bot, and answers come only from the FAQ you include.

People look this up as `ai chatbot for website github` when they want source code they can run, read, and change.

## Features

- The widget needs a title and a greeting.
- FAQ answers are exact key matches.
- An unknown question returns the fallback.
- The embed snippet is a single script line.

## Quick start

```bash
python website_chatbot_widget.py
python test_website_chatbot_widget.py
```

## Example

```python
from website_chatbot_widget import Widget
w = Widget("Acme", "Hi")
w.add("pricing", "Plans start at 20.")
print(w.reply("pricing"))
```

## How it fits together

config() returns the JSON the widget reads. embed() returns the script tag for the host page.

## Limits

Match is exact so the widget cannot wander off the FAQ.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
