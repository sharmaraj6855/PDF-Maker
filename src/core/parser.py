import os
import re
from bs4 import BeautifulSoup

class ContentParser:
    """Parses HTML and Markdown module contents for academic publishing."""

    def __init__(self, content_path):
        self.content_path = content_path

    def parse_html(self, html_content=None):
        """Parses HTML content and extracts outline/headings and text."""
        if html_content is None:
            if not os.path.exists(self.content_path):
                raise FileNotFoundError(f"Content file not found: {self.content_path}")
            with open(self.content_path, 'r', encoding='utf-8') as f:
                html_content = f.read()

        soup = BeautifulSoup(html_content, 'html.parser')
        headings = []
        for tag in soup.find_all(['h1', 'h2', 'h3']):
            headings.append({
                'level': int(tag.name[1]),
                'text': tag.get_text().strip(),
                'id': tag.get('id', '')
            })

        return {
            'soup': soup,
            'headings': headings,
            'title': soup.title.string if soup.title else (headings[0]['text'] if headings else '')
        }

