#!/usr/bin/env python3
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class CacheManager:
    def __init__(self, cache_dir: str = None):
        if cache_dir is None:
            # Use Alfred's data directory or fallback to home
            home_dir = os.path.expanduser("~")
            self.cache_dir = os.path.join(home_dir, ".alfred_quotes_cache")
        else:
            self.cache_dir = cache_dir

        self.cache_file = os.path.join(self.cache_dir, "daily_quotes.json")
        self.ensure_cache_dir()

    def ensure_cache_dir(self):
        """Ensure cache directory exists"""
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir, exist_ok=True)

    def get_daily_quotes(self) -> Optional[List[Dict]]:
        """Get cached quotes for today"""
        if not os.path.exists(self.cache_file):
            return None

        try:
            with open(self.cache_file, 'r', encoding='utf-8') as f:
                cache_data = json.load(f)

            # Check if cache is from today
            cached_date = datetime.fromisoformat(cache_data.get('date', ''))
            today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

            if cached_date.date() == today.date():
                return cache_data.get('quotes', [])

        except (json.JSONDecodeError, ValueError, KeyError):
            pass

        return None

    def save_daily_quotes(self, quotes: List[Dict]):
        """Save quotes to cache with today's date"""
        cache_data = {
            'date': datetime.now().isoformat(),
            'quotes': quotes
        }

        try:
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving cache: {e}")

    def clear_old_cache(self):
        """Remove cache files older than 7 days"""
        if not os.path.exists(self.cache_file):
            return

        try:
            with open(self.cache_file, 'r', encoding='utf-8') as f:
                cache_data = json.load(f)

            cached_date = datetime.fromisoformat(cache_data.get('date', ''))
            week_ago = datetime.now() - timedelta(days=7)

            if cached_date < week_ago:
                os.remove(self.cache_file)

        except (json.JSONDecodeError, ValueError, KeyError, FileNotFoundError):
            pass

    def get_cache_stats(self) -> Dict:
        """Get cache statistics"""
        if not os.path.exists(self.cache_file):
            return {'cached': False, 'date': None, 'quotes_count': 0}

        try:
            with open(self.cache_file, 'r', encoding='utf-8') as f:
                cache_data = json.load(f)

            return {
                'cached': True,
                'date': cache_data.get('date'),
                'quotes_count': len(cache_data.get('quotes', []))
            }
        except:
            return {'cached': False, 'date': None, 'quotes_count': 0}

if __name__ == "__main__":
    cache = CacheManager()
    stats = cache.get_cache_stats()
    print(f"Cache stats: {stats}")