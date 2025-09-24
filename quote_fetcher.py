#!/usr/bin/env python3
import json
import random
from typing import Dict, List, Optional, Tuple
try:
    import urllib.request
    import urllib.parse
    import urllib.error
except ImportError:
    print("urllib not available")

class QuoteFetcher:
    def __init__(self):
        self.apis = [
            {
                'name': 'quotable',
                'url': 'https://api.quotable.io/random',
                'params': {'minLength': 50, 'maxLength': 200},
                'parser': self._parse_quotable
            },
            {
                'name': 'zenquotes',
                'url': 'https://zenquotes.io/api/random',
                'params': {},
                'parser': self._parse_zenquotes
            },
            {
                'name': 'api_ninjas',
                'url': 'https://api.api-ninjas.com/v1/quotes',
                'params': {},
                'parser': self._parse_api_ninjas,
                'headers': {'X-Api-Key': 'YOUR_API_KEY'}  # Optional, works without key
            }
        ]

    def fetch_quotes(self, count: int = 3) -> List[Dict]:
        """Fetch multiple quotes from different APIs"""
        quotes = []

        for i in range(count):
            quote = self._fetch_single_quote()
            if quote and quote not in quotes:
                quotes.append(quote)

        # If we don't have enough unique quotes, try other APIs
        if len(quotes) < count:
            quotes.extend(self._fetch_backup_quotes(count - len(quotes)))

        return quotes[:count]

    def _fetch_single_quote(self) -> Optional[Dict]:
        """Try each API until we get a successful response"""
        for api in self.apis:
            try:
                # Build URL with parameters
                url = api['url']
                if api['params']:
                    params = urllib.parse.urlencode(api['params'])
                    url = f"{url}?{params}"

                # Create request with headers
                req = urllib.request.Request(url)
                headers = api.get('headers', {})
                for key, value in headers.items():
                    req.add_header(key, value)

                # Make request
                with urllib.request.urlopen(req, timeout=10) as response:
                    if response.status == 200:
                        data = json.loads(response.read().decode('utf-8'))
                        return api['parser'](data)

            except Exception as e:
                print(f"Error fetching from {api['name']}: {e}")
                continue

        return None

    def _fetch_backup_quotes(self, needed: int) -> List[Dict]:
        """Fetch additional quotes from different API endpoints"""
        backup_quotes = []

        # Try quotable with different parameters
        try:
            for _ in range(needed):
                tag = random.choice(['motivational', 'inspirational', 'wisdom', 'success'])
                url = f'https://api.quotable.io/random?tags={tag}'

                req = urllib.request.Request(url)
                with urllib.request.urlopen(req, timeout=10) as response:
                    if response.status == 200:
                        data = json.loads(response.read().decode('utf-8'))
                        quote = self._parse_quotable(data)
                        if quote and quote not in backup_quotes:
                            backup_quotes.append(quote)
        except:
            pass

        return backup_quotes

    def _parse_quotable(self, data: Dict) -> Dict:
        """Parse Quotable API response"""
        return {
            'text': data.get('content', ''),
            'author': data.get('author', 'Unknown'),
            'source': 'Quotable',
            'tags': data.get('tags', []),
            'link': f"https://quotable.io/quotes?author={data.get('author', '').replace(' ', '+')}"
        }

    def _parse_zenquotes(self, data: List) -> Dict:
        """Parse ZenQuotes API response"""
        if not data:
            return {}

        quote = data[0]
        return {
            'text': quote.get('q', ''),
            'author': quote.get('a', 'Unknown'),
            'source': 'ZenQuotes',
            'tags': [],
            'link': f"https://zenquotes.io/author/{quote.get('a', '').replace(' ', '_').lower()}"
        }

    def _parse_api_ninjas(self, data: List) -> Dict:
        """Parse API Ninjas response"""
        if not data:
            return {}

        quote = data[0]
        return {
            'text': quote.get('quote', ''),
            'author': quote.get('author', 'Unknown'),
            'source': 'API Ninjas',
            'tags': [quote.get('category', 'general')],
            'link': f"https://www.goodreads.com/author/quotes/{quote.get('author', '').replace(' ', '+')}"
        }

if __name__ == "__main__":
    fetcher = QuoteFetcher()
    quotes = fetcher.fetch_quotes(3)
    for quote in quotes:
        print(f"\"{quote['text']}\" - {quote['author']}")