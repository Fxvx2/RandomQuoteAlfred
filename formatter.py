#!/usr/bin/env python3
import json
from typing import Dict, List

class AlfredFormatter:
    def __init__(self):
        self.icon_path = "icon.png"

    def format_quotes_response(self, quotes: List[Dict]) -> str:
        """Format quotes for Alfred's JSON response"""
        items = []

        for i, quote in enumerate(quotes, 1):
            if not quote.get('text') or not quote.get('author'):
                continue

            # Truncate long quotes for subtitle
            text = quote['text']
            if len(text) > 100:
                text = text[:97] + "..."

            # Create copyable text
            full_quote = f'"{quote["text"]}" — {quote["author"]}'

            # Tags display
            tags_str = ""
            if quote.get('tags'):
                tags_str = f" [{', '.join(quote['tags'])}]"

            item = {
                "uid": f"quote_{i}",
                "title": f"Quote {i}: {quote['author']}",
                "subtitle": text + tags_str,
                "arg": full_quote,
                "icon": {
                    "path": self.icon_path
                },
                "text": {
                    "copy": full_quote,
                    "largetype": full_quote
                },
                "mods": {
                    "cmd": {
                        "arg": quote.get('link', ''),
                        "subtitle": f"Open {quote.get('source', 'source')} link in browser"
                    },
                    "alt": {
                        "arg": quote['text'],
                        "subtitle": "Copy quote text only"
                    },
                    "ctrl": {
                        "arg": quote['author'],
                        "subtitle": "Copy author name only"
                    }
                }
            }
            items.append(item)

        # Add refresh option
        items.append({
            "uid": "refresh_quotes",
            "title": "🔄 Get New Quotes",
            "subtitle": "Fetch fresh quotes from APIs",
            "arg": "refresh",
            "icon": {
                "path": self.icon_path
            }
        })

        return json.dumps({"items": items}, indent=2)

    def format_error_response(self, error_msg: str) -> str:
        """Format error message for Alfred"""
        items = [{
            "uid": "error",
            "title": "⚠️ Error",
            "subtitle": error_msg,
            "arg": "",
            "icon": {
                "path": self.icon_path
            }
        }]

        return json.dumps({"items": items}, indent=2)

    def format_loading_response(self) -> str:
        """Format loading message for Alfred"""
        items = [{
            "uid": "loading",
            "title": "⏳ Loading Quotes...",
            "subtitle": "Fetching daily inspiration from multiple sources",
            "arg": "",
            "icon": {
                "path": self.icon_path
            }
        }]

        return json.dumps({"items": items}, indent=2)

    def format_cached_response(self, quotes: List[Dict]) -> str:
        """Format cached quotes with cache indicator"""
        items = []

        for i, quote in enumerate(quotes, 1):
            if not quote.get('text') or not quote.get('author'):
                continue

            text = quote['text']
            if len(text) > 100:
                text = text[:97] + "..."

            full_quote = f'"{quote["text"]}" — {quote["author"]}'

            tags_str = ""
            if quote.get('tags'):
                tags_str = f" [{', '.join(quote['tags'])}]"

            item = {
                "uid": f"cached_quote_{i}",
                "title": f"💾 Today's Quote {i}: {quote['author']}",
                "subtitle": text + tags_str,
                "arg": full_quote,
                "icon": {
                    "path": self.icon_path
                },
                "text": {
                    "copy": full_quote,
                    "largetype": full_quote
                },
                "mods": {
                    "cmd": {
                        "arg": quote.get('link', ''),
                        "subtitle": f"Open {quote.get('source', 'source')} link"
                    },
                    "alt": {
                        "arg": quote['text'],
                        "subtitle": "Copy quote text only"
                    },
                    "ctrl": {
                        "arg": quote['author'],
                        "subtitle": "Copy author name only"
                    }
                }
            }
            items.append(item)

        return json.dumps({"items": items}, indent=2)

if __name__ == "__main__":
    formatter = AlfredFormatter()
    test_quotes = [
        {
            "text": "The only way to do great work is to love what you do.",
            "author": "Steve Jobs",
            "source": "Test",
            "tags": ["motivation"],
            "link": "https://example.com"
        }
    ]
    print(formatter.format_quotes_response(test_quotes))