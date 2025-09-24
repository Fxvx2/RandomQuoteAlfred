#!/usr/bin/env python3
import sys
import os
from quote_fetcher import QuoteFetcher
from cache_manager import CacheManager
from formatter import AlfredFormatter
from fallback_quotes import FallbackQuotes

def main():
    query = sys.argv[1] if len(sys.argv) > 1 else ""

    formatter = AlfredFormatter()
    cache = CacheManager()

    # Handle refresh command
    if query == "refresh":
        cache.clear_old_cache()
        quotes = fetch_fresh_quotes(formatter)
        if quotes:
            cache.save_daily_quotes(quotes)
        return

    # Try to get cached quotes first
    cached_quotes = cache.get_daily_quotes()
    if cached_quotes:
        print(formatter.format_cached_response(cached_quotes))
        return

    # Fetch fresh quotes
    quotes = fetch_fresh_quotes(formatter)

    if quotes:
        cache.save_daily_quotes(quotes)
        print(formatter.format_quotes_response(quotes))
    else:
        # Use fallback quotes if all APIs fail
        fallback = FallbackQuotes()
        fallback_quotes = fallback.get_random_quotes(3)
        print(formatter.format_quotes_response(fallback_quotes))

def fetch_fresh_quotes(formatter):
    """Fetch fresh quotes from APIs"""
    try:
        fetcher = QuoteFetcher()
        quotes = fetcher.fetch_quotes(3)

        # Filter out empty quotes
        valid_quotes = [q for q in quotes if q.get('text') and q.get('author')]

        return valid_quotes if valid_quotes else None

    except Exception as e:
        # Return None to trigger fallback
        return None

if __name__ == "__main__":
    main()