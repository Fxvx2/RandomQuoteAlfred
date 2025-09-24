#!/usr/bin/env python3
import random
from typing import List, Dict

class FallbackQuotes:
    def __init__(self):
        self.quotes_db = [
            {
                "text": "The only way to do great work is to love what you do.",
                "author": "Steve Jobs",
                "source": "Fallback Database",
                "tags": ["motivation", "work"],
                "link": "https://www.goodreads.com/author/quotes/12194.Steve_Jobs"
            },
            {
                "text": "Life is what happens to you while you're busy making other plans.",
                "author": "John Lennon",
                "source": "Fallback Database",
                "tags": ["life", "wisdom"],
                "link": "https://www.goodreads.com/author/quotes/1646.John_Lennon"
            },
            {
                "text": "The future belongs to those who believe in the beauty of their dreams.",
                "author": "Eleanor Roosevelt",
                "source": "Fallback Database",
                "tags": ["dreams", "future", "inspiration"],
                "link": "https://www.goodreads.com/author/quotes/44566.Eleanor_Roosevelt"
            },
            {
                "text": "It is during our darkest moments that we must focus to see the light.",
                "author": "Aristotle",
                "source": "Fallback Database",
                "tags": ["hope", "perseverance"],
                "link": "https://www.goodreads.com/author/quotes/2192.Aristotle"
            },
            {
                "text": "The way to get started is to quit talking and begin doing.",
                "author": "Walt Disney",
                "source": "Fallback Database",
                "tags": ["action", "motivation"],
                "link": "https://www.goodreads.com/author/quotes/3226.Walt_Disney"
            },
            {
                "text": "Don't let yesterday take up too much of today.",
                "author": "Will Rogers",
                "source": "Fallback Database",
                "tags": ["present", "wisdom"],
                "link": "https://www.goodreads.com/author/quotes/10294.Will_Rogers"
            },
            {
                "text": "You learn more from failure than from success. Don't let it stop you. Failure builds character.",
                "author": "Unknown",
                "source": "Fallback Database",
                "tags": ["failure", "learning", "character"],
                "link": "https://www.goodreads.com/quotes"
            },
            {
                "text": "If you are working on something that you really care about, you don't have to be pushed. The vision pulls you.",
                "author": "Steve Jobs",
                "source": "Fallback Database",
                "tags": ["passion", "vision", "motivation"],
                "link": "https://www.goodreads.com/author/quotes/12194.Steve_Jobs"
            },
            {
                "text": "People who are crazy enough to think they can change the world, are the ones who do.",
                "author": "Rob Siltanen",
                "source": "Fallback Database",
                "tags": ["change", "inspiration", "innovation"],
                "link": "https://www.goodreads.com/quotes"
            },
            {
                "text": "We must believe that we are gifted for something, and that this thing, at whatever cost, must be attained.",
                "author": "Marie Curie",
                "source": "Fallback Database",
                "tags": ["belief", "purpose", "determination"],
                "link": "https://www.goodreads.com/author/quotes/1986.Marie_Curie"
            },
            {
                "text": "Innovation distinguishes between a leader and a follower.",
                "author": "Steve Jobs",
                "source": "Fallback Database",
                "tags": ["innovation", "leadership"],
                "link": "https://www.goodreads.com/author/quotes/12194.Steve_Jobs"
            },
            {
                "text": "Your limitation—it's only your imagination.",
                "author": "Unknown",
                "source": "Fallback Database",
                "tags": ["limitation", "imagination", "mindset"],
                "link": "https://www.goodreads.com/quotes"
            },
            {
                "text": "Great things never come from comfort zones.",
                "author": "Unknown",
                "source": "Fallback Database",
                "tags": ["comfort zone", "growth", "challenge"],
                "link": "https://www.goodreads.com/quotes"
            },
            {
                "text": "Dream it. Wish it. Do it.",
                "author": "Unknown",
                "source": "Fallback Database",
                "tags": ["dreams", "action", "motivation"],
                "link": "https://www.goodreads.com/quotes"
            },
            {
                "text": "Success is not final, failure is not fatal: it is the courage to continue that counts.",
                "author": "Winston Churchill",
                "source": "Fallback Database",
                "tags": ["success", "failure", "courage", "perseverance"],
                "link": "https://www.goodreads.com/author/quotes/14033.Winston_Churchill"
            },
            {
                "text": "The only impossible journey is the one you never begin.",
                "author": "Tony Robbins",
                "source": "Fallback Database",
                "tags": ["journey", "beginning", "possibility"],
                "link": "https://www.goodreads.com/author/quotes/2808.Tony_Robbins"
            },
            {
                "text": "In the middle of difficulty lies opportunity.",
                "author": "Albert Einstein",
                "source": "Fallback Database",
                "tags": ["opportunity", "difficulty", "wisdom"],
                "link": "https://www.goodreads.com/author/quotes/9810.Albert_Einstein"
            },
            {
                "text": "Believe you can and you're halfway there.",
                "author": "Theodore Roosevelt",
                "source": "Fallback Database",
                "tags": ["belief", "confidence", "motivation"],
                "link": "https://www.goodreads.com/author/quotes/44567.Theodore_Roosevelt"
            },
            {
                "text": "The only person you are destined to become is the person you decide to be.",
                "author": "Ralph Waldo Emerson",
                "source": "Fallback Database",
                "tags": ["destiny", "choice", "self-improvement"],
                "link": "https://www.goodreads.com/author/quotes/12080.Ralph_Waldo_Emerson"
            },
            {
                "text": "What lies behind us and what lies before us are tiny matters compared to what lies within us.",
                "author": "Ralph Waldo Emerson",
                "source": "Fallback Database",
                "tags": ["inner strength", "wisdom", "perspective"],
                "link": "https://www.goodreads.com/author/quotes/12080.Ralph_Waldo_Emerson"
            }
        ]

    def get_random_quotes(self, count: int = 3) -> List[Dict]:
        """Get random quotes from fallback database"""
        if count >= len(self.quotes_db):
            return self.quotes_db.copy()

        return random.sample(self.quotes_db, count)

    def get_quotes_by_tag(self, tag: str, count: int = 3) -> List[Dict]:
        """Get quotes filtered by tag"""
        filtered_quotes = [q for q in self.quotes_db if tag.lower() in [t.lower() for t in q.get('tags', [])]]

        if not filtered_quotes:
            return self.get_random_quotes(count)

        if count >= len(filtered_quotes):
            return filtered_quotes

        return random.sample(filtered_quotes, count)

    def get_quotes_by_author(self, author: str, count: int = 3) -> List[Dict]:
        """Get quotes by specific author"""
        author_quotes = [q for q in self.quotes_db if author.lower() in q.get('author', '').lower()]

        if not author_quotes:
            return self.get_random_quotes(count)

        if count >= len(author_quotes):
            return author_quotes

        return random.sample(author_quotes, count)

if __name__ == "__main__":
    fallback = FallbackQuotes()
    quotes = fallback.get_random_quotes(3)
    for quote in quotes:
        print(f'"{quote["text"]}" - {quote["author"]}')